const API_BASE = "https://api.apify.com/v2";

function authHeaders(token, contentType = false) {
  const headers = { Authorization: `Bearer ${token}` };
  if (contentType) headers["Content-Type"] = "application/json";
  return headers;
}

async function parseResponse(response) {
  const text = await response.text();
  let body;
  try {
    body = text ? JSON.parse(text) : {};
  } catch {
    body = { message: text.slice(0, 500) };
  }

  if (!response.ok) {
    const error = new Error(body?.error?.message || body?.message || `Apify request failed (${response.status})`);
    error.statusCode = response.status;
    error.errorType = body?.error?.type || "apify-request-failed";
    throw error;
  }
  return body;
}

export async function testToken(token) {
  const response = await fetch(`${API_BASE}/users/me`, {
    headers: authHeaders(token)
  });
  const body = await parseResponse(response);
  return {
    authenticated: true,
    username: body?.data?.username || null,
    userId: body?.data?.id || null
  };
}

export async function startActor({ token, actorId, input, maxItems, maxTotalChargeUsd }) {
  const endpointId = actorId.replace("/", "~");
  const params = new URLSearchParams({
    waitForFinish: "60",
    restartOnError: "false",
    maxItems: String(maxItems),
    maxTotalChargeUsd: String(maxTotalChargeUsd)
  });
  const response = await fetch(`${API_BASE}/acts/${endpointId}/runs?${params}`, {
    method: "POST",
    headers: authHeaders(token, true),
    body: JSON.stringify(input)
  });
  const body = await parseResponse(response);
  return body.data;
}

export async function getRun(token, runId) {
  const response = await fetch(`${API_BASE}/actor-runs/${encodeURIComponent(runId)}`, {
    headers: authHeaders(token)
  });
  const body = await parseResponse(response);
  return body.data;
}

export async function getDatasetItems(token, datasetId, limit) {
  const params = new URLSearchParams({
    format: "json",
    clean: "true",
    limit: String(limit)
  });
  const response = await fetch(`${API_BASE}/datasets/${encodeURIComponent(datasetId)}/items?${params}`, {
    headers: authHeaders(token)
  });
  return parseResponse(response);
}

export async function waitForTerminalRun({ token, initialRun, pollIntervalMs, maxPollMinutes }) {
  const terminal = new Set(["SUCCEEDED", "FAILED", "TIMED-OUT", "ABORTED"]);
  let run = initialRun;
  const deadline = Date.now() + maxPollMinutes * 60_000;

  while (!terminal.has(run.status)) {
    if (Date.now() >= deadline) {
      const error = new Error(`Actor run did not finish within ${maxPollMinutes} minutes`);
      error.errorType = "local-poll-timeout";
      throw error;
    }
    await new Promise((resolve) => setTimeout(resolve, pollIntervalMs));
    run = await getRun(token, run.id);
  }
  return run;
}
