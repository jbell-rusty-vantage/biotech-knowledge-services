import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";

// A local fixture catalog. Dataset registration belongs to intake after promotion.
const jensen = new URL("../../docs/plans/consumer-longevity-pilot/trial-inspection/graph-design-2026-12-02/references.json", import.meta.url);
const reports = new Map([["PMC9675477", jensen]]);

export async function openTrialReference(report, entry) {
  const base = { schemaVersion: "bks-trial-reference.preview.v1", mode: "design_fixture", report, entry };
  if (!reports.has(report)) return { ...base, status: "report_unavailable" };
  const bytes = await readFile(reports.get(report));
  const ledger = JSON.parse(bytes);
  if (ledger.schemaVersion !== "trial-reference-ledger.design.1" || !/^[a-f0-9]{64}$/.test(ledger.citingSnapshot)) {
    throw new Error("Unsupported trial reference ledger");
  }
  const source = {
    article: `https://pmc.ncbi.nlm.nih.gov/articles/${report}/`,
    snapshotSha256: ledger.citingSnapshot,
    ledgerSha256: createHash("sha256").update(bytes).digest("hex")
  };
  const reference = ledger.entries.find(record => record.entry === entry);
  if (!reference) return { ...base, status: "entry_unavailable", source };
  return { ...base, status: "found", source, reference,
    citedUrl: reference.pmid ? `https://pubmed.ncbi.nlm.nih.gov/${reference.pmid}/` : null };
}
