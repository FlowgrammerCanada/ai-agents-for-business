let appConfig;
let currentResult;

const $ = (selector) => document.querySelector(selector);

async function api(path, options) {
  const response = await fetch(path, options);
  const body = await response.json();
  if (!response.ok) throw new Error(body?.error?.message || body?.message || `Request failed (${response.status})`);
  return body;
}

function escapeCsv(value) {
  const text = String(value ?? "");
  return /[",\n]/.test(text) ? `"${text.replaceAll('"', '""')}"` : text;
}

function download(filename, content, type) {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([content], { type }));
  link.download = filename;
  link.click();
  URL.revokeObjectURL(link.href);
}

function statusClass(status) {
  if (["SUCCEEDED"].includes(status)) return "good";
  if (["FAILED", "TIMED-OUT", "ABORTED"].includes(status)) return "bad";
  if (status === "EMPTY") return "warn";
  return "neutral";
}

async function loadConfig() {
  appConfig = await api("/api/config");
  $("#app-name").textContent = appConfig.name;
  $("#app-description").textContent = appConfig.description;
  $("#actor-id").value = appConfig.activeActorId;
  $("#actor-input").value = JSON.stringify(appConfig.defaultInput, null, 2);
  const capText = appConfig.inputCaps.map((cap) => {
    const rawValue = appConfig.defaultInput[cap.field];
    const value = cap.type === "arrayLength"
      ? (Array.isArray(rawValue) ? rawValue.length : "invalid")
      : cap.type === "lineCount"
        ? (typeof rawValue === "string" ? rawValue.split(/\r?\n/).filter((line) => line.trim()).length : "invalid")
        : rawValue;
    return `${cap.label}: ${value}/${cap.maximum}`;
  }).join(" · ");
  $("#cap-label").textContent = capText;
  $("#cost-cap").textContent = ` · absolute run charge cap: US$${appConfig.maxTotalChargeUsd}`;
  if (!appConfig.tokenConfigured) $("#token-status").textContent = "Token not configured";
}

async function testConnection() {
  const status = $("#token-status");
  status.className = "status neutral";
  status.textContent = "Testing…";
  try {
    const result = await api("/api/token-test");
    status.className = "status good";
    status.textContent = result.username ? `Connected as ${result.username}` : "Connected";
  } catch (error) {
    status.className = "status bad";
    status.textContent = error.message;
  }
}

async function loadRuns() {
  const runs = await api("/api/runs");
  const body = $("#runs-body");
  body.replaceChildren();
  if (!runs.length) {
    const row = document.createElement("tr");
    row.innerHTML = '<td colspan="5" class="empty">No runs yet</td>';
    body.append(row);
    return;
  }
  for (const run of runs) {
    const row = document.createElement("tr");
    const resultButton = run.analysisPath
      ? `<button class="text-button result-link" data-run-id="${run.localRunId}">Open</button>`
      : "—";
    const apifyRun = run.apifyRunId
      ? `<a href="https://console.apify.com/actors/runs/${encodeURIComponent(run.apifyRunId)}" target="_blank" rel="noreferrer">${run.apifyRunId.slice(0, 8)}…</a>`
      : "—";
    row.innerHTML = `
      <td>${new Date(run.startedAt).toLocaleString()}</td>
      <td><span class="status ${statusClass(run.status)}">${run.status}</span></td>
      <td>${run.sourceCount ?? 0}</td>
      <td>${apifyRun}</td>
      <td>${resultButton}</td>`;
    body.append(row);
  }
  document.querySelectorAll(".result-link").forEach((button) => {
    button.addEventListener("click", () => openResult(button.dataset.runId));
  });
}

function renderResult(result) {
  currentResult = result;
  $("#results-empty").hidden = true;
  $("#results").hidden = false;
  $("#summary").textContent = result.executiveSummary;
  const warnings = $("#warnings");
  warnings.replaceChildren(...(result.warnings || []).map((warning) => {
    const item = document.createElement("p");
    item.className = "message warning";
    item.textContent = warning;
    return item;
  }));
  const evidence = $("#evidence");
  evidence.replaceChildren(...(result.evidence || []).map((item) => {
    const row = document.createElement("li");
    if (item.sourceUrl) {
      const link = document.createElement("a");
      link.href = item.sourceUrl;
      link.target = "_blank";
      link.rel = "noreferrer";
      link.textContent = `${item.id} · ${item.title}`;
      row.append(link);
    } else row.textContent = `${item.id} · ${item.title} · source URL missing`;
    return row;
  }));
  $("#download-md").disabled = false;
  $("#download-csv").disabled = false;
}

async function openResult(localRunId) {
  renderResult(await api(`/api/results/${encodeURIComponent(localRunId)}`));
}

async function runEngine() {
  const button = $("#run-button");
  const message = $("#run-message");
  let input;
  try {
    input = JSON.parse($("#actor-input").value);
  } catch {
    message.hidden = false;
    message.className = "message error";
    message.textContent = "Actor input is not valid JSON.";
    return;
  }
  button.disabled = true;
  button.textContent = "Running…";
  message.hidden = false;
  message.className = "message";
  message.textContent = "Actor started. Keep this page open while the capped run finishes.";
  try {
    const result = await api("/api/runs", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ actorId: appConfig.activeActorId, input })
    });
    message.className = result.status === "EMPTY" ? "message warning" : "message success";
    message.textContent = result.status === "EMPTY"
      ? "Run succeeded but returned no records. Adjust the real input; do not invent findings."
      : `Run complete: ${result.sourceCount} raw records saved.`;
    renderResult(result.analysis);
    await loadRuns();
  } catch (error) {
    message.className = "message error";
    message.textContent = error.message;
    await loadRuns();
  } finally {
    button.disabled = false;
    button.textContent = "Run growth engine";
  }
}

$("#token-test").addEventListener("click", testConnection);
$("#run-button").addEventListener("click", runEngine);
$("#refresh-runs").addEventListener("click", loadRuns);
$("#download-md").addEventListener("click", () => download("growth-engine-result.md", currentResult.markdown || "", "text/markdown"));
$("#download-csv").addEventListener("click", () => {
  const rows = [["evidence_id", "title", "source_url", "collected_at"], ...(currentResult.evidence || []).map((item) => [item.id, item.title, item.sourceUrl, item.collectedAt])];
  download("growth-engine-evidence.csv", rows.map((row) => row.map(escapeCsv).join(",")).join("\n"), "text/csv");
});

await loadConfig();
await loadRuns();
