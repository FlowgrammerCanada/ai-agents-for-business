function firstValue(record, keys) {
  for (const key of keys) {
    const value = record?.[key];
    if (typeof value === "string" && value.trim()) return value.trim();
  }
  return null;
}

function evidenceFromRecord(record, index) {
  const sourceUrl = firstValue(record, [
    "sourceUrl", "url", "link", "inputUrl", "postUrl", "reviewUrl", "searchPageUrl", "website"
  ]);
  const title = firstValue(record, ["title", "name", "headline", "caption", "text"]) || `Record ${index + 1}`;
  return {
    id: `E${String(index + 1).padStart(3, "0")}`,
    title: title.slice(0, 180),
    sourceUrl,
    collectedAt: firstValue(record, ["scrapedAt", "collectedAt", "timestamp", "publishedAtDate", "date"])
  };
}

export async function analyzeRecords({ records, actorId, collectedAt }) {
  const evidence = records.slice(0, 25).map(evidenceFromRecord);
  const linkedCount = evidence.filter((item) => item.sourceUrl).length;
  const warnings = [];
  if (!records.length) warnings.push("Nothing was collected. Do not generate findings.");
  if (records.length && linkedCount === 0) warnings.push("No source URLs were detected. Customize normalization before grading.");

  return {
    status: records.length ? "starter-analysis" : "empty",
    executiveSummary: records.length
      ? `${records.length} raw records were collected through ${actorId}. Replace this starter analyzer with the selected guide’s scoring and decision logic.`
      : "Nothing material was collected for this run.",
    findings: [],
    evidence,
    warnings,
    actorId,
    collectedAt,
    markdown: [
      "# Growth Engine Result",
      "",
      records.length ? `Collected ${records.length} records through \`${actorId}\`.` : "Nothing material was collected.",
      "",
      "## Evidence",
      ...evidence.map((item) => `- ${item.id}: ${item.sourceUrl ? `[${item.title}](${item.sourceUrl})` : item.title}`),
      "",
      "## Build status",
      "The shared shell is working. Implement the selected guide’s analysis and output template before grading v0."
    ].join("\n")
  };
}
