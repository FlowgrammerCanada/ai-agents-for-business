import { mkdir, readFile, rename, writeFile } from "node:fs/promises";
import path from "node:path";

const DATA_ROOT = path.resolve("data");
const RUNS_PATH = path.join(DATA_ROOT, "runs.json");

async function ensureDirectories() {
  await mkdir(path.join(DATA_ROOT, "raw"), { recursive: true });
  await mkdir(path.join(DATA_ROOT, "analysis"), { recursive: true });
}

async function readJson(filePath, fallback) {
  try {
    return JSON.parse(await readFile(filePath, "utf8"));
  } catch (error) {
    if (error.code === "ENOENT") return fallback;
    throw error;
  }
}

async function writeJsonAtomic(filePath, value) {
  await ensureDirectories();
  const tempPath = `${filePath}.tmp`;
  await writeFile(tempPath, `${JSON.stringify(value, null, 2)}\n`, "utf8");
  await rename(tempPath, filePath);
}

export async function listRuns() {
  return readJson(RUNS_PATH, []);
}

export async function upsertRun(runRecord) {
  const runs = await listRuns();
  const index = runs.findIndex((item) => item.localRunId === runRecord.localRunId);
  if (index >= 0) runs[index] = { ...runs[index], ...runRecord };
  else runs.unshift(runRecord);
  await writeJsonAtomic(RUNS_PATH, runs.slice(0, 100));
  return runRecord;
}

export async function saveRaw(localRunId, payload) {
  const filePath = path.join(DATA_ROOT, "raw", `${localRunId}.json`);
  await writeJsonAtomic(filePath, payload);
  return path.relative(process.cwd(), filePath);
}

export async function saveAnalysis(localRunId, payload) {
  const filePath = path.join(DATA_ROOT, "analysis", `${localRunId}.json`);
  await writeJsonAtomic(filePath, payload);
  return path.relative(process.cwd(), filePath);
}

export async function getAnalysis(localRunId) {
  return readJson(path.join(DATA_ROOT, "analysis", `${localRunId}.json`), null);
}
