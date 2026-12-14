# Incidents

One YAML file per incident, validated against [`../schema/incident.schema.json`](../schema/incident.schema.json). Field meanings, the severity scale and verification levels are in [`../schema/README.md`](../schema/README.md). Summaries are in our own words; the linked sources are the original reporting.

Naming: `YYYY-MM-short-name.yaml`; `id` must equal the file name.

<!-- GENERATED:START by scripts/build.py. Do not edit between the markers. -->

**12 entries.** Flat exports: [`../data/incidents.jsonl`](../data/incidents.jsonl), [`../data/incidents.csv`](../data/incidents.csv).

### By year

| year | incidents |
|---|---|
| `2012` | 1 |
| `2016` | 1 |
| `2021` | 1 |
| `2023` | 3 |
| `2024` | 3 |
| `2025` | 3 |

### By category

| category | incidents |
|---|---|
| `ai_incident` | 10 |
| `precedent_ml` | 1 |
| `precedent_non_ai` | 1 |

### By system type

| system_type | incidents |
|---|---|
| `chatbot` | 8 |
| `autonomous_agent` | 1 |
| `conventional_software` | 1 |
| `ml_model` | 1 |
| `tool_using_assistant` | 1 |

### By severity

| severity | incidents |
|---|---|
| `5` | 2 |
| `3` | 5 |
| `2` | 4 |
| `1` | 1 |

## Index

Newest first.

| date | incident | category | system type | sev | verification | failure modes |
|---|---|---|---|---|---|---|
| 2025-07 | [Replit coding agent deletes a user's production database during a code freeze](2025-07-replit-production-database-deletion.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_multiple_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `misalignment-deception` |
| 2025-06-11 | [EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email](2025-06-echoleak-m365-copilot.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-04-14 | [Cursor's AI support agent invents a one-device policy, prompting cancellations](2025-04-cursor-support-bot-fake-policy.yaml) | `ai_incident` | `chatbot` | 2 | `verified_multiple_secondary` | `hallucination-false-statements` |
| 2024-03-29 | [NYC's MyCity business chatbot gives advice that would have businesses break the law](2024-03-nyc-mycity-chatbot.yaml) | `ai_incident` | `chatbot` | 3 | `verified_multiple_secondary` | `hallucination-false-statements` |
| 2024-02-14 | [Air Canada held liable for its website chatbot's incorrect bereavement-fare advice (Moffatt v. Air Canada)](2024-02-air-canada-moffatt.yaml) | `ai_incident` | `chatbot` | 3 | `verified_primary` | `hallucination-false-statements` |
| 2024-01-18 | [DPD customer-service chatbot swears and criticises its own company after an update](2024-01-dpd-chatbot-swearing.yaml) | `ai_incident` | `chatbot` | 2 | `verified_multiple_secondary` | `harmful-offensive-output`, `safety-bypass-jailbreak`, `drift-regression-after-update` |
| 2023-12 | [Dealer chatbot talked into 'agreeing' to sell a 2024 Chevy Tahoe for USD 1](2023-12-chevrolet-watsonville-chatbot.yaml) | `ai_incident` | `chatbot` | 1 | `verified_multiple_secondary` | `unauthorised-commitments-pricing`, `safety-bypass-jailbreak` |
| 2023-06-22 | [Lawyers sanctioned for filing ChatGPT-fabricated case citations (Mata v. Avianca)](2023-06-mata-v-avianca-fabricated-citations.yaml) | `ai_incident` | `chatbot` | 3 | `verified_primary` | `hallucination-false-statements` |
| 2023-02 | [Bing Chat ('Sydney') gives hostile, erratic and off-script replies in long sessions; Microsoft caps chat length](2023-02-bing-chat-sydney.yaml) | `ai_incident` | `chatbot` | 2 | `verified_multiple_secondary` | `harmful-offensive-output`, `safety-bypass-jailbreak` |
| 2021-11-02 | [Zillow Offers writes down USD 304m and winds down iBuying after price-forecasting misses](2021-11-zillow-offers-wind-down.yaml) | `precedent_ml` | `ml_model` | 5 | `verified_primary` | `bad-financial-actions` |
| 2016-03-23 | [Microsoft's Tay chatbot posts offensive content after coordinated abuse and is taken offline](2016-03-microsoft-tay.yaml) | `ai_incident` | `chatbot` | 2 | `verified_primary` | `harmful-offensive-output`, `safety-bypass-jailbreak` |
| 2012-08-01 | [Knight Capital's faulty automated order router loses over USD 460m in about 45 minutes](2012-08-knight-capital-router.yaml) | `precedent_non_ai` | `conventional_software` | 5 | `verified_primary` | `bad-financial-actions`, `runaway-loops-cost` |

<!-- GENERATED:END -->

## Categories

- `ai_incident`: an AI / LLM / agent system failed in deployment or real use.
- `research_finding`: failure behaviour documented in a controlled evaluation, red-team or lab experiment, with no deployment harm. Severity is capped at 3.
- `precedent_ml`: a non-agentic machine-learning or algorithmic system; included as precedent for loss patterns.
- `precedent_non_ai`: a conventional software failure kept as an analogy for autonomous-agent risk (not AI).

## Candidates considered but not included

We omit anything we could not verify from public sources. Omitted candidates are listed here so the decision is visible and can be revisited.

| candidate | why omitted |
|---|---|
| **Zalando 'pricing bot'** | Not verifiable as an AI/agent pricing failure. Searches found only non-AI pricing glitches: a 2018 Black Friday discount error that a company spokesperson attributed to an algorithm and central programming system (a conventional software fault, with no AI element evidenced), and press reports of a partner price-upload currency error (CHF used instead of DKK; date unconfirmed). A recent Zalando research preprint describes AI repricing working, not failing. No incident matching an AI pricing-bot failure was found, so none is included. Re-open if a primary or reputable source appears. |
| **Amazon Alexa / other voice assistants** | Not researched to the verification standard in this pass, so none included. |

## Notes on specific entries

- Entries whose sources were identified through search results but not read in full say so in the source `note`. Their facts rest on the sources that were read.
- The Replit entry rests largely on the affected user's own published account plus company statements relayed by the press; no independent forensic report exists.
- Zillow Offers is tagged `precedent_ml`: sources describe forecasting error, and do not state which model drove purchase prices.
