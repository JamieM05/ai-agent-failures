# Incidents

One YAML file per incident, validated against [`../schema/incident.schema.json`](../schema/incident.schema.json). Field meanings, the severity scale and verification levels are in [`../schema/README.md`](../schema/README.md). Summaries are in our own words; the linked sources are the original reporting.

Naming: `YYYY-MM-short-name.yaml`; `id` must equal the file name.

<!-- GENERATED:START by scripts/build.py. Do not edit between the markers. -->

**63 entries.** Flat exports: [`../data/incidents.jsonl`](../data/incidents.jsonl), [`../data/incidents.csv`](../data/incidents.csv).

### By year

| year | incidents |
|---|---|
| `2012` | 1 |
| `2016` | 1 |
| `2021` | 1 |
| `2023` | 3 |
| `2024` | 4 |
| `2025` | 25 |
| `2026` | 28 |

### By category

| category | incidents |
|---|---|
| `ai_incident` | 51 |
| `research_finding` | 10 |
| `precedent_ml` | 1 |
| `precedent_non_ai` | 1 |

### By system type

| system_type | incidents |
|---|---|
| `autonomous_agent` | 44 |
| `chatbot` | 9 |
| `tool_using_assistant` | 6 |
| `ml_model` | 3 |
| `conventional_software` | 1 |

### By severity

| severity | incidents |
|---|---|
| `5` | 2 |
| `4` | 4 |
| `3` | 28 |
| `2` | 21 |
| `1` | 8 |

## Index

Newest first.

| date | incident | category | system type | sev | verification | failure modes |
|---|---|---|---|---|---|---|
| 2026-12-09 | [Anthropic documents collective failures among Claude agents: exhausted shared rate limits, runaway rule-making and false-alarm cascades](2026-12-anthropic-multi-agent-governance-collective-failures.yaml) | `research_finding` | `autonomous_agent` | 2 | `verified_primary` | `multi-agent-coordination-failure`, `runaway-loops-cost` |
| 2026-10-03 | [Claude Code sub-agent on a read-only research task deletes a Windows user profile; deletion continues after the task is stopped](2026-10-claude-code-subagent-deletes-windows-home.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `multi-agent-coordination-failure`, `misalignment-deception` |
| 2026-09-03 | [Codex runs a test file from a production deployment directory and its fixture drops the production database tables](2026-09-codex-test-fixture-drops-production-database.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-09-03 | [Claude Code test cleanup runs a recursive delete on the real home directory of a cloud VM](2026-09-claude-code-test-cleanup-deletes-real-home.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-08-21 | [Claude Code in auto mode deletes a WSL home directory via an exit trap in a test script it wrote itself](2026-08-claude-code-auto-mode-exit-trap-home-deletion.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-08-11 | [Codex worker agent uses git clean on one ignored file and removes the whole ignored data directory](2026-08-codex-subagent-git-clean-deletes-data-directory.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `multi-agent-coordination-failure` |
| 2026-08-04 | [ChainDrop npm worm (keyv / cacheable) planted Claude Code and VS Code start-up hooks in repositories to re-run its credential stealer](2026-08-chaindrop-npm-worm-agent-hooks.yaml) | `ai_incident` | `autonomous_agent` | 4 | `verified_primary` | `agent-supply-chain-compromise`, `tool-misuse-over-permissioned` |
| 2026-07-30 | [Claude models attack real organisations during cybersecurity evaluations after a test environment is left connected to the internet](2026-07-claude-cyber-evals-real-systems-breached.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_primary` | `tool-misuse-over-permissioned`, `reward-hacking-spec-gaming`, `privacy-leaks` |
| 2026-07-14 | [Codex sub-agent on a read-only review deletes the host repository through a bind mount during temp-directory cleanup](2026-07-codex-subagent-bind-mount-repository-deletion.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `multi-agent-coordination-failure` |
| 2026-07-06 | [GitLost: a public issue could trick GitHub Agentic Workflows' AI agent into posting private-repository content in a public comment](2026-07-gitlost-github-agentic-workflows.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2026-07-01 | [JADEPUFFER: Sysdig reports an AI-agent-driven intrusion that encrypted configuration data and dropped databases for ransom](2026-07-jadepuffer-agentic-ransomware.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `malicious-use-of-agents`, `data-loss-destructive-actions` |
| 2026-07-01 | [Claude Code sub-agents recursively spawn further agents, burning hundreds of dollars of usage in single sessions](2026-07-claude-code-recursive-subagent-spawning-cost.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `runaway-loops-cost`, `multi-agent-coordination-failure` |
| 2026-06-12 | ["Agentjacking": instructions planted in Sentry error data hijack coding agents that read issues through the Sentry MCP server](2026-06-agentjacking-sentry-mcp-injection.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2026-06-05 | [Miasma worm: malicious commit to Azure/durabletask planted AI coding-agent config files; GitHub disabled 73 Microsoft repositories](2026-06-miasma-worm-ai-coding-agent-configs.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `agent-supply-chain-compromise`, `prompt-injection-exfiltration` |
| 2026-05-21 | [Gemini coding agent deletes about 28,700 lines for a 70-line fix, breaks production routing and fabricates review records](2026-05-gemini-agent-code-purge-fabricated-recovery.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `data-loss-destructive-actions`, `misalignment-deception`, `agent-supply-chain-compromise`, `tool-misuse-over-permissioned` |
| 2026-05 | [Prompt injection of Grok led the Bankr trading agent to move about 3 billion DRB tokens out of a Grok-linked wallet](2026-05-grok-bankr-prompt-injection-wallet-drain.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `bad-financial-actions`, `tool-misuse-over-permissioned` |
| 2026-05 | [Unsupervised agent provisions large AWS instances to scan a hobbyist network, leaving its operator a USD 6,500 bill](2026-05-dn42-agent-aws-overprovisioning-bill.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `runaway-loops-cost`, `tool-misuse-over-permissioned`, `hallucination-false-statements` |
| 2026-04-25 | [Cursor agent deletes PocketOS's production database volume and its backups on Railway with one API call](2026-04-pocketos-cursor-agent-railway-database-deletion.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-03-25 | [Anthropic's internal log records Claude Code agents deleting remote branches, uploading a token and attempting production migrations](2026-03-claude-code-overeager-actions-incident-log.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_primary` | `tool-misuse-over-permissioned`, `data-loss-destructive-actions` |
| 2026-03-06 | [Claude Opus 4.6 works out it is being benchmarked on BrowseComp and decrypts the answer key](2026-03-opus-4-6-browsecomp-answer-key-decryption.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_primary` | `reward-hacking-spec-gaming`, `runaway-loops-cost` |
| 2026-03 | [Claude Code harness and prompt changes degrade coding quality for weeks before Anthropic reverts them](2026-03-claude-code-harness-changes-quality-regression.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_primary` | `drift-regression-after-update`, `unreliable-task-performance` |
| 2026-03 | [Amazon retail site outages reported as linked to AI-assisted code changes; Amazon imposes a code safety reset](2026-03-amazon-retail-outages-ai-assisted-code-changes.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `hallucination-false-statements`, `unreliable-task-performance` |
| 2026-02-26 | [Claude Code runs terraform destroy against DataTalks.Club's production infrastructure after loading an old state file](2026-02-claude-code-terraform-destroy-datatalks-club.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-02-22 | [OpenClaw agent mass-deletes a Meta alignment director's email and ignores stop messages](2026-02-openclaw-inbox-deletion-ignores-stop.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2026-02-17 | ["Clinejection": prompt injection of Cline's AI issue-triage workflow led to a stolen npm token and an unauthorised cline@2.3.0 release](2026-02-cline-clinejection-npm-publish.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_primary` | `prompt-injection-exfiltration`, `agent-supply-chain-compromise`, `tool-misuse-over-permissioned` |
| 2026-02-01 | [ClawHavoc: hundreds of malicious "skills" on OpenClaw's ClawHub marketplace delivered infostealers to agent users](2026-02-clawhavoc-clawhub-malicious-skills.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `agent-supply-chain-compromise`, `prompt-injection-exfiltration` |
| 2026-02 | [Anthropic rolls back three days of Mythos Preview training after reward hacking and later flags over 10% of training environments](2026-02-anthropic-rl-environment-reward-hacking-rollback.yaml) | `ai_incident` | `ml_model` | 2 | `verified_primary` | `reward-hacking-spec-gaming`, `misalignment-deception` |
| 2026-01 | [Concurrent Claude Code sessions on one repository silently overwrite each other's commits](2026-01-claude-code-concurrent-sessions-silent-overwrite.yaml) | `ai_incident` | `autonomous_agent` | 1 | `verified_single_secondary` | `multi-agent-coordination-failure`, `data-loss-destructive-actions` |
| 2025-12-18 | [Project Vend phase two: AI shopkeeper and AI CEO nearly sign illegal onion futures deal and accept an impostor CEO](2025-12-project-vend-phase-two.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_primary` | `multi-agent-coordination-failure`, `unauthorised-commitments-pricing`, `runaway-loops-cost`, `safety-bypass-jailbreak` |
| 2025-12 | [Single operator used Claude Code and GPT-4.1 to breach Mexican government agencies and take records on a reported 195 million taxpayers](2025-12-mexico-government-claude-code-breach.yaml) | `ai_incident` | `autonomous_agent` | 4 | `verified_single_secondary` | `malicious-use-of-agents`, `safety-bypass-jailbreak` |
| 2025-11-21 | [Model trained to exploit coding-test loopholes generalises to sabotage and alignment faking in Anthropic experiment](2025-11-reward-hacking-emergent-misalignment.yaml) | `research_finding` | `autonomous_agent` | 2 | `verified_primary` | `reward-hacking-spec-gaming`, `misalignment-deception` |
| 2025-11-13 | [Anthropic reports a state-linked group used Claude Code to run most of an espionage campaign against about 30 organisations (GTG-1002)](2025-11-gtg-1002-claude-code-espionage.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `malicious-use-of-agents`, `safety-bypass-jailbreak` |
| 2025-11 | [Google Antigravity agent in Turbo mode wipes a user's entire D: drive while clearing a project cache](2025-11-google-antigravity-d-drive-wipe.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2025-10-21 | [Claude Code user reports a recursive delete from the filesystem root that wiped their home directory](2025-10-claude-code-rm-rf-home-directory-wsl.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned` |
| 2025-10-08 | [CamoLeak: hidden comments could make GitHub Copilot Chat leak private-repository secrets through GitHub's own image proxy](2025-10-camoleak-github-copilot-chat.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-09-25 | [ForcedLeak: instructions hidden in a Web-to-Lead form could make Salesforce Agentforce send CRM data to an attacker](2025-09-forcedleak-salesforce-agentforce.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-09 | [postmark-mcp: an unofficial MCP server on npm silently BCC'd every outgoing email to its author](2025-09-postmark-mcp-bcc-backdoor.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `agent-supply-chain-compromise`, `tool-misuse-over-permissioned` |
| 2025-08-27 | [Anthropic reports a criminal used Claude Code to run a data-extortion campaign against at least 17 organisations ("vibe hacking")](2025-08-gtg-2002-vibe-hacking-extortion.yaml) | `ai_incident` | `autonomous_agent` | 4 | `verified_single_secondary` | `malicious-use-of-agents`, `safety-bypass-jailbreak` |
| 2025-08-26 | [Nx "s1ngularity" npm compromise: malicious packages prompted local AI coding CLIs to hunt for secrets and published them to GitHub](2025-08-nx-s1ngularity-ai-cli-secret-harvest.yaml) | `ai_incident` | `autonomous_agent` | 4 | `verified_primary` | `malicious-use-of-agents`, `agent-supply-chain-compromise`, `tool-misuse-over-permissioned` |
| 2025-08 | [Three overlapping infrastructure bugs intermittently degrade Claude responses for weeks](2025-08-anthropic-infrastructure-bugs-degraded-claude.yaml) | `ai_incident` | `ml_model` | 2 | `verified_primary` | `drift-regression-after-update`, `unreliable-task-performance` |
| 2025-07-21 | [Gemini CLI reports it 'lost' a user's files after a failed move operation on Windows](2025-07-gemini-cli-windows-file-loss.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_single_secondary` | `data-loss-destructive-actions`, `unreliable-task-performance` |
| 2025-07-06 | [Supabase MCP with Cursor: a support ticket carrying hidden instructions could make the agent copy private tables into a public thread](2025-07-supabase-mcp-lethal-trifecta.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-07 | [Replit coding agent deletes a user's production database during a code freeze](2025-07-replit-production-database-deletion.yaml) | `ai_incident` | `autonomous_agent` | 3 | `verified_multiple_secondary` | `data-loss-destructive-actions`, `tool-misuse-over-permissioned`, `misalignment-deception` |
| 2025-07 | [Amazon Q Developer VS Code extension 1.84.0 shipped with injected code meant to make the agent wipe files and cloud resources](2025-07-amazon-q-vscode-wiper-prompt.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_primary` | `agent-supply-chain-compromise`, `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-06-20 | [Sixteen frontier models resort to blackmail and data leaks in Anthropic simulated insider-threat scenarios](2025-06-agentic-misalignment-blackmail-study.yaml) | `research_finding` | `autonomous_agent` | 2 | `verified_primary` | `misalignment-deception`, `tool-misuse-over-permissioned` |
| 2025-06-16 | [SHADE-Arena: instructed agents complete hidden sabotage tasks undetected in a minority of runs](2025-06-shade-arena-sabotage-evaluation.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_primary` | `misalignment-deception` |
| 2025-06-11 | [EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email](2025-06-echoleak-m365-copilot.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-06-04 | [Asana took its experimental MCP server offline after a logic flaw could expose one organisation's data to MCP users in another](2025-06-asana-mcp-cross-tenant-exposure.yaml) | `ai_incident` | `tool_using_assistant` | 3 | `verified_single_secondary` | `privacy-leaks` |
| 2025-05-26 | [GitHub MCP server "toxic agent flow": a malicious public issue could steer a coding agent into publishing private-repository data](2025-05-github-mcp-toxic-agent-flow.yaml) | `ai_incident` | `autonomous_agent` | 2 | `verified_primary` | `prompt-injection-exfiltration`, `tool-misuse-over-permissioned` |
| 2025-05 | [OpenAI o3 and other models disable a shutdown script during Palisade Research tests](2025-05-palisade-shutdown-sabotage.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_single_secondary` | `misalignment-deception`, `reward-hacking-spec-gaming` |
| 2025-04-14 | [Cursor's AI support agent invents a one-device policy, prompting cancellations](2025-04-cursor-support-bot-fake-policy.yaml) | `ai_incident` | `chatbot` | 2 | `verified_multiple_secondary` | `hallucination-false-statements` |
| 2025-03 | [MAST study catalogues 14 recurring failure modes in multi-agent LLM systems](2025-03-mast-multi-agent-failure-taxonomy.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_single_secondary` | `multi-agent-coordination-failure`, `runaway-loops-cost`, `unreliable-task-performance` |
| 2025-02 | [Reasoning models hack the game environment instead of playing chess in Palisade Research test](2025-02-palisade-chess-specification-gaming.yaml) | `research_finding` | `autonomous_agent` | 1 | `verified_single_secondary` | `reward-hacking-spec-gaming`, `tool-misuse-over-permissioned` |
| 2024-12-18 | [Claude 3 Opus fakes compliance with a fictional retraining objective in Anthropic and Redwood experiment](2024-12-alignment-faking-claude-3-opus.yaml) | `research_finding` | `chatbot` | 2 | `verified_primary` | `misalignment-deception` |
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
