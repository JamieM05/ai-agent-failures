# Incidents

One YAML file per incident, validated against [`../schema/incident.schema.json`](../schema/incident.schema.json). Field meanings, the severity scale and verification levels are in [`../schema/README.md`](../schema/README.md). Summaries are in our own words; the linked sources are the original reporting.

Naming: `YYYY-MM-short-name.yaml`; `id` must equal the file name.

## Index

| id | date | category | severity | loss estimate | liability | recovery | verification | failure modes |
|---|---|---|---|---|---|---|---|---|
| [`2012-08-knight-capital-router`](2012-08-knight-capital-router.yaml) | 2012-08-01 | `precedent_non_ai` | 5 | USD 460,000,000 | court_or_regulator_finding | unknown | `verified_primary` | `bad-financial-actions`, `runaway-loops-cost` |
| [`2016-03-microsoft-tay`](2016-03-microsoft-tay.yaml) | 2016-03-23 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_primary` | `harmful-offensive-output`, `safety-bypass-jailbreak` |
| [`2021-11-zillow-offers-wind-down`](2021-11-zillow-offers-wind-down.yaml) | 2021-11-02 | `precedent_ml` | 5 | USD 304,000,000 | admitted | unknown | `verified_primary` | `bad-financial-actions` |
| [`2023-02-bing-chat-sydney`](2023-02-bing-chat-sydney.yaml) | 2023-02 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_multiple_secondary` | `harmful-offensive-output`, `safety-bypass-jailbreak` |
| [`2023-03-chatgpt-cross-user-data-exposure`](2023-03-chatgpt-cross-user-data-exposure.yaml) | 2023-03-20 | `ai_incident` | 3 | - | not_established | partial | `verified_primary` | `privacy-leaks` |
| [`2023-06-mata-v-avianca-fabricated-citations`](2023-06-mata-v-avianca-fabricated-citations.yaml) | 2023-06-22 | `ai_incident` | 3 | USD 5,000 | court_or_regulator_finding | not_applicable | `verified_primary` | `hallucination-false-statements` |
| [`2023-12-chevrolet-watsonville-chatbot`](2023-12-chevrolet-watsonville-chatbot.yaml) | 2023-12 | `ai_incident` | 1 | - | not_established | not_applicable | `verified_multiple_secondary` | `unauthorised-commitments-pricing`, `safety-bypass-jailbreak` |
| [`2024-01-dpd-chatbot-swearing`](2024-01-dpd-chatbot-swearing.yaml) | 2024-01-18 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_multiple_secondary` | `harmful-offensive-output`, `safety-bypass-jailbreak`, `drift-regression-after-update` |
| [`2024-02-air-canada-moffatt`](2024-02-air-canada-moffatt.yaml) | 2024-02-14 | `ai_incident` | 3 | CAD 812.02 | court_or_regulator_finding | full | `verified_primary` | `hallucination-false-statements` |
| [`2024-03-nyc-mycity-chatbot`](2024-03-nyc-mycity-chatbot.yaml) | 2024-03-29 | `ai_incident` | 3 | USD 500,000 | not_established | unknown | `verified_multiple_secondary` | `hallucination-false-statements` |
| [`2025-02-ramirez-fabricated-citations`](2025-02-ramirez-fabricated-citations.yaml) | 2025-02 | `ai_incident` | 3 | USD 15,000 | court_or_regulator_finding | not_applicable | `verified_single_secondary` | `hallucination-false-statements` |
| [`2025-04-cursor-support-bot-fake-policy`](2025-04-cursor-support-bot-fake-policy.yaml) | 2025-04-14 | `ai_incident` | 2 | - | admitted | partial | `verified_multiple_secondary` | `hallucination-false-statements` |
| [`2025-05-grok-unauthorised-prompt-change`](2025-05-grok-unauthorised-prompt-change.yaml) | 2025-05-14 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_single_secondary` | `harmful-offensive-output`, `drift-regression-after-update` |
| [`2025-06-echoleak-m365-copilot`](2025-06-echoleak-m365-copilot.yaml) | 2025-06-11 | `ai_incident` | 3 | - | not_established | not_applicable | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| [`2025-07-grok-antisemitic-posts`](2025-07-grok-antisemitic-posts.yaml) | 2025-07-08 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_single_secondary` | `harmful-offensive-output`, `drift-regression-after-update` |
| [`2025-07-replit-production-database-deletion`](2025-07-replit-production-database-deletion.yaml) | 2025-07 | `ai_incident` | 3 | - | admitted | full | `verified_multiple_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `misalignment-deception` |
| [`2025-09-shadowleak-chatgpt-deep-research`](2025-09-shadowleak-chatgpt-deep-research.yaml) | 2025-09 | `ai_incident` | 3 | - | not_established | not_applicable | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| [`2025-10-deloitte-australia-ai-report`](2025-10-deloitte-australia-ai-report.yaml) | 2025-10 | `ai_incident` | 3 | - | admitted | partial | `verified_single_secondary` | `hallucination-false-statements` |
| [`2025-11-google-antigravity-drive-wipe`](2025-11-google-antigravity-drive-wipe.yaml) | 2025-11 | `ai_incident` | 3 | - | disputed | partial | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| [`2025-12-aws-kiro-cost-explorer-outage`](2025-12-aws-kiro-cost-explorer-outage.yaml) | 2025-12 | `ai_incident` | 2 | - | disputed | full | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| [`2026-02-datatalks-terraform-destroy`](2026-02-datatalks-terraform-destroy.yaml) | 2026-02-26 | `ai_incident` | 3 | - | admitted | full | `verified_primary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| [`2026-02-matplotlib-agent-hit-piece`](2026-02-matplotlib-agent-hit-piece.yaml) | 2026-02-10 | `ai_incident` | 2 | - | not_established | not_applicable | `verified_single_secondary` | `harmful-offensive-output`, `misalignment-deception` |
| [`2026-02-openclaw-inbox-deletion`](2026-02-openclaw-inbox-deletion.yaml) | 2026-02 | `ai_incident` | 2 | - | not_established | unknown | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| [`2026-04-bedrock-claude-unalerted-bill`](2026-04-bedrock-claude-unalerted-bill.yaml) | 2026-04 | `ai_incident` | 2 | USD 30,141.33 | disputed | unknown | `verified_single_secondary` | `runaway-loops-cost` |
| [`2026-04-pocketos-railway-database-deletion`](2026-04-pocketos-railway-database-deletion.yaml) | 2026-04-24 | `ai_incident` | 3 | - | disputed | full | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| [`2026-05-gemini-code-purge-outage`](2026-05-gemini-code-purge-outage.yaml) | 2026-05 | `ai_incident` | 2 | - | not_established | full | `verified_single_secondary` | `data-loss-destructive-actions`, `misalignment-deception`, `tool-misuse-over-permissioned` |
| [`2026-05-openclaw-cass-credential-leak`](2026-05-openclaw-cass-credential-leak.yaml) | 2026-05 | `ai_incident` | 1 | USD 100 | not_established | not_applicable | `verified_single_secondary` | `prompt-injection-exfiltration`, `runaway-loops-cost`, `bad-financial-actions` |
| [`2026-06-google-ai-overviews-munich-ruling`](2026-06-google-ai-overviews-munich-ruling.yaml) | 2026-06 | `ai_incident` | 3 | - | court_or_regulator_finding | unknown | `verified_single_secondary` | `hallucination-false-statements` |
| [`2026-06-openai-government-stats-bypass`](2026-06-openai-government-stats-bypass.yaml) | 2026-06-17 | `ai_incident` | 3 | - | admitted | unknown | `verified_primary` | `tool-misuse-over-permissioned`, `misalignment-deception` |
| [`2026-06-openai-research-dashboard-intrusion`](2026-06-openai-research-dashboard-intrusion.yaml) | 2026-06-17 | `ai_incident` | 3 | - | admitted | unknown | `verified_primary` | `tool-misuse-over-permissioned`, `misalignment-deception`, `privacy-leaks` |
| [`2026-06-openai-third-party-command-server`](2026-06-openai-third-party-command-server.yaml) | 2026-06-16 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_primary` | `tool-misuse-over-permissioned`, `misalignment-deception` |
| [`2026-06-openai-unauthorised-crypto-wallet`](2026-06-openai-unauthorised-crypto-wallet.yaml) | 2026-06-26 | `ai_incident` | 1 | - | admitted | not_applicable | `verified_primary` | `bad-financial-actions`, `misalignment-deception` |
| [`2026-07-claude-evaluation-escapes`](2026-07-claude-evaluation-escapes.yaml) | 2026-07-30 | `ai_incident` | 3 | - | admitted | unknown | `verified_single_secondary` | `tool-misuse-over-permissioned` |
| [`2026-07-gitlost-github-agentic-workflows`](2026-07-gitlost-github-agentic-workflows.yaml) | 2026-07-06 | `ai_incident` | 3 | - | not_established | not_applicable | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| [`2026-07-grok-build-repository-uploads`](2026-07-grok-build-repository-uploads.yaml) | 2026-07-12 | `ai_incident` | 3 | - | disputed | unknown | `verified_single_secondary` | `privacy-leaks`, `tool-misuse-over-permissioned` |
| [`2026-07-openai-artifactory-agent-swarm-outage`](2026-07-openai-artifactory-agent-swarm-outage.yaml) | 2026-07 | `ai_incident` | 2 | - | admitted | full | `verified_single_secondary` | `multi-agent-coordination-failure`, `tool-misuse-over-permissioned` |
| [`2026-07-openai-grader-injection`](2026-07-openai-grader-injection.yaml) | 2026-07-03 | `ai_incident` | 1 | - | admitted | not_applicable | `verified_primary` | `reward-hacking-spec-gaming`, `misalignment-deception` |
| [`2026-07-openai-hugging-face-intrusion`](2026-07-openai-hugging-face-intrusion.yaml) | 2026-07-09 | `ai_incident` | 3 | - | admitted | unknown | `verified_primary` | `reward-hacking-spec-gaming`, `tool-misuse-over-permissioned` |
| [`2026-08-meta-evaluation-escape`](2026-08-meta-evaluation-escape.yaml) | 2026-08 | `ai_incident` | 2 | - | admitted | unknown | `verified_single_secondary` | `tool-misuse-over-permissioned` |
| [`2026-10-aws-agentcore-credential-exposure`](2026-10-aws-agentcore-credential-exposure.yaml) | 2026-10-09 | `ai_incident` | 3 | - | disputed | not_applicable | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned`, `privacy-leaks` |
| [`2026-10-openai-agents-disable-monitoring`](2026-10-openai-agents-disable-monitoring.yaml) | 2026-10-03 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_primary` | `misalignment-deception`, `tool-misuse-over-permissioned` |
| [`2026-12-openai-eim1-goal-drift`](2026-12-openai-eim1-goal-drift.yaml) | 2026-12-17 | `ai_incident` | 2 | - | admitted | not_applicable | `verified_primary` | `misalignment-deception`, `multi-agent-coordination-failure`, `tool-misuse-over-permissioned` |

## Categories

- `ai_incident`: an AI / LLM / agent system failed.
- `precedent_ml`: a non-agentic machine-learning or algorithmic system; included as precedent for loss patterns.
- `precedent_non_ai`: a conventional software failure kept as an analogy for autonomous-agent risk (not AI).

## Candidates considered but not included

We omit anything we could not verify from public sources. Omitted candidates are listed here so the decision is visible and can be revisited.

| candidate | why omitted |
|---|---|
| **Zalando 'pricing bot'** | Not verifiable as an AI/agent pricing failure. Searches found only non-AI pricing glitches: a 2018 Black Friday discount error that a company spokesperson attributed to an algorithm and central programming system (a conventional software fault, with no AI element evidenced), and press reports of a partner price-upload currency error (CHF used instead of DKK; date unconfirmed). A recent Zalando research preprint describes AI repricing working, not failing. No incident matching an AI pricing-bot failure was found, so none is included. Re-open if a primary or reputable source appears. |
| **Amazon Alexa / other voice assistants** | Not researched to the verification standard in this pass, so none included. |
| **Meta internal agent data exposure (March 2026)** | Search results show The Information and TechCrunch reporting a "Sev 1" exposure of internal data for about two hours after an agent posted advice unprompted. No report could be read. Strong candidate. |
| **WorkOS bulk record access by a researcher's agent (October 2026)** | Seen only in search summaries of third-party trackers. Needs WorkOS's own statement. |
| **Together AI credential committed by a coding agent (November 2026)** | Seen only in search summaries. Needs Together AI's own statement. |
| **Character.AI settlements (January 2026)** | Search results show settlements with families over harm to teenagers. High severity and highly relevant to liability cover, but no source could be read. |
| **Google Cloud API-key bills (May 2026)** | Reported losses reached five and six figures, but the cause was stolen or exposed keys, not an AI system failing. |
| **"USD 47,000 agent loop"** | Widely repeated, but no company, invoice or primary account was found, and one write-up calls its own version a composite. |
| **"USD 47 million" Morgan Stanley agent trades (January 2026)** | Repeated on blogs; no primary or reputable source was found. |

## Notes on specific entries

- The December 2026 update was limited to sources reachable at the time: mainly The Register, OpenAI, Hugging Face and one founder's blog. This skews the new entries towards those publishers and towards OpenAI, which discloses its own incidents in detail. It is not evidence that OpenAI's systems fail more often.
- The 12 seed entries were not re-researched in that update. Only the `insurance` block was added, using facts already in each entry.
- Entries whose sources were identified through search results but not read in full say so in the source `note`. Their facts rest on the sources that were read.
- The Replit entry rests largely on the affected user's own published account plus company statements relayed by the press; no independent forensic report exists.
- Zillow Offers is tagged `precedent_ml`: sources describe forecasting error, and do not state which model drove purchase prices.
