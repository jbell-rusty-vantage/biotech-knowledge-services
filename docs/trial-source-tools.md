# PubMed and ClinicalTrials.gov source tools

The four commands in `scripts/trial_sources.py` read public NCBI E-utilities and ClinicalTrials.gov v2. They require Python 3 and curl on PATH. Run these examples from the biotech repository.

```sh
python scripts/trial_sources.py pubmed-search '("nicotinamide riboside"[Title/Abstract] AND pterostilbene[Title/Abstract])' --size 20 --offset 0
python scripts/trial_sources.py pubmed-get 35998039,29184669
python scripts/trial_sources.py trials-search '(nicotinamide riboside AND pterostilbene) OR EH301' --field intervention --size 20
python scripts/trial_sources.py trial-get NCT03754842
```

Search pages accept 1–100 hits. Pass the returned PubMed offset or ClinicalTrials.gov token (`--token`) to continue. PubMed fetch accepts 1–40 unique PMIDs. A response includes the original request URL, retrieval time and SHA-256 of provider bytes. Preserve a snapshot separately when byte-for-byte replay is required. A projected report supplies first-pass metadata and abstracts or registered outcomes. Full texts, primary endpoint reconciliation, registry history and posted results require deeper source retrieval.

The ClinicalTrials.gov default is `--field term` for broad text searches. Use `--field intervention` for the API's intervention search parameter (`query.intr`). The MCP `field` argument accepts the same values. Carry that field, query and page size forward with each token. Keep the total returned on the first page. A page can return `count: null` when the provider omits its total. Follow `nextToken` until it is null.

## Local MCP binding

The standalone entry uses the executor's installed MCP SDK and Zod. Supply a provider argument to restrict tool visibility. Set a tool request timeout of at least 90 seconds to accommodate bounded provider retries. It accepts one in-flight request per process. Separate research workers should share a provider quota when the service is deployed.

```json
{
  "mcpServers": {
    "biotech-pubmed": {
      "command": "node",
      "args": ["apps/executor/trial-sources-mcp.mjs", "pubmed"],
      "cwd": "<absolute path to biotech-knowledge-services>"
    },
    "biotech-clinicaltrials": {
      "command": "node",
      "args": ["apps/executor/trial-sources-mcp.mjs", "clinicaltrials"],
      "cwd": "<absolute path to biotech-knowledge-services>"
    }
  }
}
```

The default scope provides `pubmed_search`, `pubmed_get`, `trials_search` and `trial_get` through one stdio child. Use the combined scope to minimize local processes. The SDK runs on Node 22+ and resolves in the installed workspace. The wrapper uses `python` on Windows and `python3` elsewhere. Each child exits when the client closes stdio.

```sh
node apps/executor/trial-sources-smoke.mjs
node apps/executor/trial-sources-smoke.mjs --live
```

The offline smoke checks discovery, tool scopes and invalid input. The live option exercises all four calls against the Jensen record before closing the child. These commands do not require an executor token or database.

## Eve integration boundary

Bind each provider skill and only its matching tools to the appropriate agent as part of the mission request. This local entry supports stdio. Using it from a hosted Eve runtime requires either packaging the Node/Python/curl process tree on a host that permits stdio children or exposing the same bounded tools via an authenticated remote MCP service. Shared quotas, persistent source caching, durable audit records, and deployment validation remain service integration work.
