# Financial Research AI Agent

[Portfolio home](../../README.md)

**Business problem.** Financial analysts need to retrieve facts and narrative disclosures from SEC filings, reconcile fiscal periods and units, and verify citations before using an answer. A fluent answer can still refer to the wrong quarter or cite a table that omits the reported amount.

**Project.** A Columbia University team built a financial research prototype that routes natural-language questions to structured facts, filing passages, or relationship evidence. It validates evidence before calculation or synthesis and surfaces missing coverage. The prototype ran in a local browser and API environment.

**My role.** I contributed demo implementation and packaging, reproducibility documentation, and a review patch incorporated into the team integration. My review focused on retrieval and fallback behavior, reporting-period disclosure, and tying numeric claims to supporting citations.

## System architecture

![Sanitized architecture showing the browser, orchestration, three retrieval backends, an optional MCP boundary, and citation-checked output](figures/agent-architecture.png)

The browser sends a query to a Python/FastAPI service. The team’s workflow checks company and reporting-period coverage and chooses an eligible route. Vector RAG retrieves filing passages and tables from Chroma. Structured retrieval reads exact financial facts from DuckDB. Graph retrieval uses Neo4j for claims and supported relationships. A deterministic calculator handles supported comparisons after the inputs have been validated.

The prototype uses a configurable LLM at query interpretation and answer generation, alongside rule-based parsing and validation. The interpretation step extracts fields such as issuer, fiscal period, and intent. The orchestration layer chooses tools with coverage and routing policies. The answer step receives selected evidence and returns citations to the source filings. Numeric verification and reporting-period checks can reject a generated answer.

## Planning and tool calls

![Workflow showing query interpretation, coverage checks, retrieval, a bounded fallback, and cited output or abstention](figures/evidence-workflow.png)

1. Normalize the issuer and reporting period. Classify the intent as an exact financial fact, a disclosure, a supported calculation, or a relationship query.
2. Check coverage and select a primary retrieval tool. Pass scoped company, period, and query arguments.
3. Validate the returned evidence for provenance, relevance, company, period, and applicable units. Where eligible, try a bounded alternative and validate the new evidence. If adequate evidence is unavailable, return an explicit abstention.
4. For a supported comparison, compute the result from validated numbers. In full mode, the answer generator can synthesize narrative evidence. Apply final citation and numeric checks before returning an answer.

### Model Context Protocol integration

The latest local handoff added a configurable MCP client over standard input/output for capability descriptions and selected tool calls. Its structured retrieval path communicated with a real DuckDB backend. Direct Python adapters also supported retrieval, with a configured Python fallback for MCP transport failure. Coverage-based abstentions and explicit tool rejections retained their original statuses. Graph search and neighbor calls were wired through MCP. Live Agent → MCP → Neo4j verification remained open at handoff.

## Evaluation and verified results

The team used deterministic regression tests for parsing, routing, and citation behavior. Browser acceptance exercised specific query types with a real backend or a live model where indicated. Offline replays held the input evidence and candidate answers fixed to isolate validation changes. These are recorded case results.

| Test scope | Observed result | What it verifies |
| --- | --- | --- |
| Live browser, annual financial fact and segment disclosure | Both cases returned cited answers. Query interpretation and answer generation completed via the live model in both cases. | Selected end-to-end flows with numeric and narrative sources |
| Live browser, cross-company comparison and coverage gap | The comparison returned a deterministic calculation after live interpretation. The uncovered query returned an explicit abstention with zero citations. | A calculator path and a coverage-aware refusal |
| Real MCP session and direct graph retrieval | A structured financial fact was returned over MCP with DuckDB. A separate retrieval-only ownership case succeeded over the direct Neo4j adapter. | Two working integrations with different transport and backend scopes |
| Quarterly validation replay | Three repaired quarterly cases passed offline replay. The replay also rejected altered amounts, periods, currencies, or citations. | Evidence selection and validation for those cases |
| Targeted handoff regression | Ten tests passed in the handoff checkout. A standalone deadline test did not complete in that checkout and had passed in an earlier run. | Scoped regression evidence for fallback and financial validation |

For an annual fact, the prototype returned Apple FY2024 net sales of **USD 391,035 million**, consistent with the publicly filed annual report. The case outcome and filing are distinct evidence. [Apple FY2024 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm)

## Engineering challenges

| Failure observed | How the team addressed it |
| --- | --- |
| Structured evidence contained a value and date, but the evidence text lacked enough metric and period context. | Bind the total, metric, fiscal period, units, and filing provenance before synthesis and validation. |
| A table continuation was cited even though it lacked the amount asserted in the answer. | Select evidence that supports the amount and period together. Preserve citation identity so the validator can reject unsupported claims. |
| Repeated parent passages exceeded the answer-stage context budget. | Reduce repeated context and pass focused evidence to the model while preserving the source citations in the application. |
| A backend returned candidates that failed evidence checks. | Track returned and accepted evidence separately and allow a bounded eligible fallback. |

## Team ownership and status

My direct work covered demo packaging, demo API/UI and orchestration materials, and reproducibility documentation. The team’s integration record also credits my review patch. The merged revision included additional work by teammates. Core LangGraph orchestration, retrieval indexes and adapters, data and graph ingestion, shared evaluation, and upstream UI development were team workstreams.

The local working prototype and the merged team version have separate histories. The browser, MCP, graph, and replay evidence above comes from specific configurations. The latest local changes had no confirmed joint live run combining MCP, Neo4j, and LLM synthesis. The three repaired quarterly cases still needed a live rerun on the handoff version. Broader evaluation and production deployment remained open. Multi-agent supervision was a proposed extension.

## Limitations and next steps

A small acceptance checklist demonstrates behavior for selected cases. Measuring answer accuracy, abstention quality, citation entailment, and latency would require a labeled evaluation set spanning issuers, periods, and query types. For a joint acceptance run, the team would pin the agent revision, backend revisions, and corpus snapshot and verify each tool attempt, evidence decision, and answer outcome.

This write-up uses original, redrawn diagrams and summarizes project behavior. Its example cites a public filing. Project code, prompts, internal evaluation records, and deployment details are held in the project environment.
