# Local Eve research and planning

<a id="start"></a>

Eight local Eve contracts ran against the dedicated BKS executor. All eight leads returned a findings file, drafted an intent and called graph_plan. All eight first drafts received HTTP 400 BKS_PARSE_REJECTED. Common errors included missing proposals and invalid capture-method syntax. Seven lead turns completed. Elysium saved its two deliverables and reached a runtime pause before its final reply. The initial arm therefore delivered research but zero accepted graph plans and zero verified writes. [Per-mission evidence](mission-results.json)

The local host admitted provider-specific contracts using live OpenAI GPT-6.1 Terra leads and Anthropic Claude Sonnet 5.5 reviewers. The model endpoints confirmed account access before inference. The release registers Terra for direct billing and uses a conservative long-context ceiling for the mission check. Eight independent windows allowed $0.65 and 90,000 new input tokens each. An additional retrieval-review window allowed $0.30 and 35,000 new input tokens. The session reserved $9 OpenAI and $15 Anthropic including outstanding child usage. The runtime checks drawn usage at call boundaries. It cannot implement an exact prepaid limit. [Contracts](contracts/evidence-qualia-v1.json) · [Terra pricing](https://developers.openai.com/api/docs/models/gpt-6.1-terra)

**Observed cost.** The original eight missions and follow-up generated 66 direct-model usage receipts. Fresh input, cache reads/writes and output yield estimated charges of $0.466517 OpenAI and $0.305622 Anthropic at the assumed standard tiers. The provider invoice and cache-write retention were unavailable. Some reviewers requested native bash or web_fetch despite being asked to use the provided evidence only. Those events appear in the role traces, and their infrastructure costs remain unavailable. Query embedding charges belong to the separate retrieval arm. [Per-call token and timing trace](model-calls.jsonl) · [Mission totals and original output digests](mission-results.json)

**Review correction.** Both initial Qualia and TruDiagnostic Sonnet reviewers returned general reasoning and issued no tool calls. A new diagnostic contract required the reviewer to search for the exact HbA1c passage. Sonnet called the authenticated local evidence bridge once. The saved answer identified DXR04-14 at rank one, page 16, the HbA1c row, the repeated-phrase ambiguity, and the absence of causal efficacy evidence. It is one demonstrated reviewer lookup in one follow-up case. The change combined an explicit lookup requirement with a newly available search capability, so their individual effects cannot be attributed from this comparison. [Review contract](review-contract.json) · [Page and quote witness](../document-proof.json)

**Replay.** Run the BKS loopback executor and capture the public inputs first. Start the local Eve development host from BKS with the script below. Source inputs live in the ignored pilot store. The direct model credentials are ordinary host environment variables. The runner seeds captures, a schema slice and an intent-format example as read-only research inputs by convention. Each role has its own output paths and fresh contract ID. Use a new version suffix for a rerun, and reserve its spend first. The earlier eight original sessions used the default Eve workflow directory. The launcher now isolates new workflow storage. [Loopback launcher](start-eve.ps1) · [Contract composer](run.py) · [Scrubbed audit](audit.py) · [Usage exporter](publish.py)

```powershell
./docs/plans/consumer-longevity-pilot/eve/start-eve.ps1
# In another shell, from the same BKS root
python -B docs/plans/consumer-longevity-pilot/eve/run.py submit qualia --version replay1
python -B docs/plans/consumer-longevity-pilot/eve/run.py status qualia --version replay1
python -B docs/plans/consumer-longevity-pilot/eve/audit.py evidence-qualia-replay1
```
