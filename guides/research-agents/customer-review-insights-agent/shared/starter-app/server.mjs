import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { analyzeRecords } from "./src/analyze.mjs";
import { getDatasetItems, startActor, testToken, waitForTerminalRun } from "./src/apify-client.mjs";
import { getAnalysis, listRuns, saveAnalysis, saveRaw, upsertRun } from "./src/storage.mjs";

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_ROOT = path.join(ROOT, "public");

async function loadEnv() {
  try {
    const content = await readFile(path.join(ROOT, ".env"), "utf8");
    for (const line of content.split(/\r?\n/)) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith("#")) continue;
      const separator = trimmed.indexOf("=");
      if (separator < 1) continue;
      const key = trimmed.slice(0, separator).trim();
      const value = trimmed.slice(separator + 1).trim().replace(/^['"]|['"]$/g, "");
      if (!(key in process.env)) process.env[key] = value;
    }
  } catch (error) {
    if (error.code !== "ENOENT") throw error;
  }
}

await loadEnv();

const configPath = path.resolve(ROOT, process.env.AGENT_CONFIG_PATH || "./config/agent.json");
let config;
try {
  config = JSON.parse(await readFile(configPath, "utf8"));
} catch (error) {
  if (error.code !== "ENOENT") throw error;
  config = JSON.parse(await readFile(path.join(ROOT, "config/agent.example.json"), "utf8"));
}

function json(response, status, body) {
  response.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
  response.end(`${JSON.stringify(body)}\n`);
}

function publicConfig() {
  return {
    name: config.name,
    description: config.description,
    activeActorId: config.activeActorId,
    defaultInput: config.defaultInput,
    inputCaps: config.inputCaps || [config.inputCap],
    maxDatasetItems: config.maxDatasetItems,
    maxTotalChargeUsd: config.maxTotalChargeUsd,
    tokenConfigured: Boolean(process.env.APIFY_TOKEN)
  };
}

function measuredCapValue(input, cap) {
  const value = input[cap.field];
  if (cap.type === "arrayLength") return Array.isArray(value) ? value.length : Number.NaN;
  if (cap.type === "lineCount") {
    if (typeof value !== "string") return Number.NaN;
    return value.split(/\r?\n/).map((line) => line.trim()).filter(Boolean).length;
  }
  return Number(value);
}

function safeError(error, stage) {
  return {
    stage,
    type: error.errorType || "application-error",
    message: String(error.message || error).replace(/apify_api_[A-Za-z0-9_-]+/g, "[REDACTED]")
  };
}

function invalid(message) {
  const error = new Error(message);
  error.statusCode = 400;
  error.errorType = "invalid-guide-input";
  return error;
}

async function bodyJson(request, maximumBytes = 1_000_000) {
  const chunks = [];
  let size = 0;
  for await (const chunk of request) {
    size += chunk.length;
    if (size > maximumBytes) throw new Error("Request body is too large");
    chunks.push(chunk);
  }
  return JSON.parse(Buffer.concat(chunks).toString("utf8") || "{}");
}

function validateRunRequest(payload) {
  const actorId = payload.actorId || config.activeActorId;
  if (!config.allowedActorIds.includes(actorId)) throw invalid("Actor is not in the guide allowlist");
  if (!payload.input || typeof payload.input !== "object" || Array.isArray(payload.input)) throw invalid("Actor input must be a JSON object");
  const caps = config.inputCaps || [config.inputCap];
  if (!caps.length || caps.some((cap) => !cap)) throw invalid("At least one input cap must be configured");
  const capValues = {};
  for (const cap of caps) {
    const value = measuredCapValue(payload.input, cap);
    if (!Number.isFinite(value) || value < cap.minimum || value > cap.maximum) {
      throw invalid(`${cap.field} ${cap.type === "arrayLength" || cap.type === "lineCount" ? "count " : ""}must be between ${cap.minimum} and ${cap.maximum}`);
    }
    capValues[cap.field] = value;
  }
  if (!(config.maxDatasetItems > 0 && config.maxDatasetItems <= 500)) throw invalid("maxDatasetItems must be between 1 and 500");
  if (!(config.maxTotalChargeUsd > 0 && config.maxTotalChargeUsd <= 5)) throw invalid("maxTotalChargeUsd must be greater than 0 and no more than 5");
  return { actorId, input: payload.input, capValues };
}

async function executeRun(payload) {
  const { actorId, input, capValues } = validateRunRequest(payload);
  if (!process.env.APIFY_TOKEN) throw invalid("APIFY_TOKEN is not configured in .env");
  const localRunId = `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
  const startedAt = new Date().toISOString();
  await upsertRun({ localRunId, actorId, startedAt, status: "STARTING", sourceCount: 0, caps: capValues });

  let stage = "actor-start";
  try {
    const initialRun = await startActor({
      token: process.env.APIFY_TOKEN,
      actorId,
      input,
      maxItems: config.maxDatasetItems,
      maxTotalChargeUsd: config.maxTotalChargeUsd
    });
    await upsertRun({ localRunId, apifyRunId: initialRun.id, status: initialRun.status || "RUNNING" });

    stage = "actor-run";
    const finishedRun = await waitForTerminalRun({
      token: process.env.APIFY_TOKEN,
      initialRun,
      pollIntervalMs: config.pollIntervalMs,
      maxPollMinutes: config.maxPollMinutes
    });
    if (finishedRun.status !== "SUCCEEDED") {
      const error = new Error(finishedRun.statusMessage || `Actor ended with ${finishedRun.status}`);
      error.errorType = `actor-${finishedRun.status.toLowerCase()}`;
      throw error;
    }

    stage = "dataset-fetch";
    const records = await getDatasetItems(process.env.APIFY_TOKEN, finishedRun.defaultDatasetId, config.maxDatasetItems);
    const collectedAt = new Date().toISOString();
    const rawPath = await saveRaw(localRunId, {
      localRunId,
      apifyRunId: finishedRun.id,
      actorId,
      collectedAt,
      records
    });

    stage = "analysis";
    const analysis = await analyzeRecords({ records, actorId, collectedAt, input });
    const analysisPath = await saveAnalysis(localRunId, analysis);
    const finalStatus = records.length ? "SUCCEEDED" : "EMPTY";
    await upsertRun({
      localRunId,
      apifyRunId: finishedRun.id,
      status: finalStatus,
      finishedAt: new Date().toISOString(),
      sourceCount: records.length,
      rawPath,
      analysisPath,
      usageTotalUsd: finishedRun.usageTotalUsd ?? null
    });
    return { localRunId, status: finalStatus, sourceCount: records.length, analysis };
  } catch (error) {
    const failure = safeError(error, stage);
    await upsertRun({ localRunId, status: "FAILED", finishedAt: new Date().toISOString(), error: failure });
    error.publicFailure = failure;
    throw error;
  }
}

const contentTypes = new Map([
  [".html", "text/html; charset=utf-8"],
  [".js", "text/javascript; charset=utf-8"],
  [".css", "text/css; charset=utf-8"]
]);

async function serveStatic(requestPath, response) {
  const relative = requestPath === "/" ? "index.html" : requestPath.slice(1);
  const resolved = path.resolve(PUBLIC_ROOT, relative);
  if (!resolved.startsWith(`${PUBLIC_ROOT}${path.sep}`) && resolved !== path.join(PUBLIC_ROOT, "index.html")) return false;
  try {
    const body = await readFile(resolved);
    response.writeHead(200, { "Content-Type": contentTypes.get(path.extname(resolved)) || "application/octet-stream" });
    response.end(body);
    return true;
  } catch (error) {
    if (error.code === "ENOENT") return false;
    throw error;
  }
}

const server = createServer(async (request, response) => {
  const url = new URL(request.url, "http://127.0.0.1");
  try {
    if (request.method === "GET" && url.pathname === "/api/config") return json(response, 200, publicConfig());
    if (request.method === "GET" && url.pathname === "/api/runs") return json(response, 200, await listRuns());
    if (request.method === "GET" && url.pathname === "/api/token-test") {
      if (!process.env.APIFY_TOKEN) return json(response, 400, { authenticated: false, message: "APIFY_TOKEN is not configured" });
      return json(response, 200, await testToken(process.env.APIFY_TOKEN));
    }
    if (request.method === "GET" && url.pathname.startsWith("/api/results/")) {
      const localRunId = url.pathname.split("/").pop();
      const analysis = await getAnalysis(localRunId);
      return analysis ? json(response, 200, analysis) : json(response, 404, { message: "Result not found" });
    }
    if (request.method === "POST" && url.pathname === "/api/runs") {
      try {
        return json(response, 201, await executeRun(await bodyJson(request)));
      } catch (error) {
        return json(response, error.statusCode && error.statusCode < 500 ? 400 : 500, { error: error.publicFailure || safeError(error, "validation") });
      }
    }
    if (request.method === "GET" && await serveStatic(url.pathname, response)) return;
    json(response, 404, { message: "Not found" });
  } catch (error) {
    json(response, 500, { error: safeError(error, "server") });
  }
});

const port = Number(process.env.PORT || 8788);
server.listen(port, "127.0.0.1", () => {
  process.stdout.write(`AI Growth Engine starter app: http://127.0.0.1:${port}\n`);
});
