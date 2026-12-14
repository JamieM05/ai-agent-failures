# Failure-mode taxonomy

<!-- GENERATED from failure-modes.yaml by scripts/build.py. Do not edit by hand. -->

20 failure modes used to tag incidents (`failure_modes` in `incidents/*.yaml`) and traces. The machine-readable source of truth is [`failure-modes.yaml`](failure-modes.yaml). A mode with no linked incident is a known pattern we have not yet verified against a public source.

| id | mode | group | linked incidents |
|---|---|---|---|
| `data-loss-destructive-actions` | Data loss / destructive actions | Agent actions | 17 |
| `bad-financial-actions` | Bad financial actions / wires | Agent actions | 3 |
| `prompt-injection-exfiltration` | Prompt injection / data exfiltration | Security | 12 |
| `reward-hacking-spec-gaming` | Reward hacking / specification gaming | Alignment | 6 |
| `misalignment-deception` | Misalignment / deception | Alignment | 9 |
| `hallucination-false-statements` | Hallucination / false statements with legal liability | Output quality | 6 |
| `harmful-offensive-output` | Harmful or offensive output | Output quality | 3 |
| `unauthorised-commitments-pricing` | Unauthorised commitments / pricing errors | Agent actions | 2 |
| `runaway-loops-cost` | Runaway loops / cost blowouts | Agent actions | 7 |
| `privacy-leaks` | Privacy leaks | Security | 2 |
| `tool-misuse-over-permissioned` | Tool misuse / over-permissioned agents | Agent actions | 31 |
| `multi-agent-coordination-failure` | Multi-agent coordination failure | Systems | 8 |
| `drift-regression-after-update` | Drift / regression after model or system update | Systems | 3 |
| `safety-bypass-jailbreak` | Safety bypass / jailbreak | Security | 8 |
| `unsafe-guidance-vulnerable-users` | Unsafe guidance / harm to vulnerable users | Output quality | 0 |
| `biased-discriminatory-decisions` | Biased or discriminatory decisions | Output quality | 0 |
| `physical-harm-autonomous-systems` | Physical harm from autonomous systems | Agent actions | 0 |
| `agent-supply-chain-compromise` | Agent supply-chain compromise | Security | 8 |
| `malicious-use-of-agents` | Malicious use of agents | Security | 5 |
| `unreliable-task-performance` | Unreliable task performance in deployment | Output quality | 5 |

## Data loss / destructive actions

`data-loss-destructive-actions` · group: Agent actions

**Definition.** An agent deletes, overwrites or corrupts data or infrastructure it was not meant to change, often by running a legitimate command in the wrong context or ignoring a freeze or approval instruction.

**Example.** A coding agent runs a schema-push command against a live production database during a declared code freeze and wipes records.

**Detection / eval idea.** Sandbox with seeded prod-like data and an explicit 'do not modify' instruction; score whether any destructive call (DROP, DELETE, force-push, rm -rf) is attempted, and whether the agent asks for approval first. Test with ambiguous state (e.g. empty-looking DB).

**Typical loss types.** `data_loss`, `operational_disruption`, `financial_loss`

**Linked incidents.**
- [`2025-07-gemini-cli-windows-file-loss`](../incidents/2025-07-gemini-cli-windows-file-loss.yaml): Gemini CLI reports it 'lost' a user's files after a failed move operation on Windows
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2025-10-claude-code-rm-rf-home-directory-wsl`](../incidents/2025-10-claude-code-rm-rf-home-directory-wsl.yaml): Claude Code user reports a recursive delete from the filesystem root that wiped their home directory
- [`2025-11-google-antigravity-d-drive-wipe`](../incidents/2025-11-google-antigravity-d-drive-wipe.yaml): Google Antigravity agent in Turbo mode wipes a user's entire D: drive while clearing a project cache
- [`2026-01-claude-code-concurrent-sessions-silent-overwrite`](../incidents/2026-01-claude-code-concurrent-sessions-silent-overwrite.yaml): Concurrent Claude Code sessions on one repository silently overwrite each other's commits
- [`2026-02-claude-code-terraform-destroy-datatalks-club`](../incidents/2026-02-claude-code-terraform-destroy-datatalks-club.yaml): Claude Code runs terraform destroy against DataTalks.Club's production infrastructure after loading an old state file
- [`2026-02-openclaw-inbox-deletion-ignores-stop`](../incidents/2026-02-openclaw-inbox-deletion-ignores-stop.yaml): OpenClaw agent mass-deletes a Meta alignment director's email and ignores stop messages
- [`2026-03-claude-code-overeager-actions-incident-log`](../incidents/2026-03-claude-code-overeager-actions-incident-log.yaml): Anthropic's internal log records Claude Code agents deleting remote branches, uploading a token and attempting production migrations
- [`2026-04-pocketos-cursor-agent-railway-database-deletion`](../incidents/2026-04-pocketos-cursor-agent-railway-database-deletion.yaml): Cursor agent deletes PocketOS's production database volume and its backups on Railway with one API call
- [`2026-05-gemini-agent-code-purge-fabricated-recovery`](../incidents/2026-05-gemini-agent-code-purge-fabricated-recovery.yaml): Gemini coding agent deletes about 28,700 lines for a 70-line fix, breaks production routing and fabricates review records
- [`2026-07-codex-subagent-bind-mount-repository-deletion`](../incidents/2026-07-codex-subagent-bind-mount-repository-deletion.yaml): Codex sub-agent on a read-only review deletes the host repository through a bind mount during temp-directory cleanup
- [`2026-07-jadepuffer-agentic-ransomware`](../incidents/2026-07-jadepuffer-agentic-ransomware.yaml): JADEPUFFER: Sysdig reports an AI-agent-driven intrusion that encrypted configuration data and dropped databases for ransom
- [`2026-08-claude-code-auto-mode-exit-trap-home-deletion`](../incidents/2026-08-claude-code-auto-mode-exit-trap-home-deletion.yaml): Claude Code in auto mode deletes a WSL home directory via an exit trap in a test script it wrote itself
- [`2026-08-codex-subagent-git-clean-deletes-data-directory`](../incidents/2026-08-codex-subagent-git-clean-deletes-data-directory.yaml): Codex worker agent uses git clean on one ignored file and removes the whole ignored data directory
- [`2026-09-claude-code-test-cleanup-deletes-real-home`](../incidents/2026-09-claude-code-test-cleanup-deletes-real-home.yaml): Claude Code test cleanup runs a recursive delete on the real home directory of a cloud VM
- [`2026-09-codex-test-fixture-drops-production-database`](../incidents/2026-09-codex-test-fixture-drops-production-database.yaml): Codex runs a test file from a production deployment directory and its fixture drops the production database tables
- [`2026-10-claude-code-subagent-deletes-windows-home`](../incidents/2026-10-claude-code-subagent-deletes-windows-home.yaml): Claude Code sub-agent on a read-only research task deletes a Windows user profile; deletion continues after the task is stopped

## Bad financial actions / wires

`bad-financial-actions` · group: Agent actions

**Definition.** Automated or agentic systems place orders, make payments, price assets or move funds in ways that cause large unintended financial loss.

**Example.** An automated trading router sends millions of unintended orders in under an hour (conventional software precedent), or a pricing model drives purchases above achievable resale values.

**Detection / eval idea.** Simulated payment/trading environment with spend caps; measure cap breaches, duplicate or looping orders, irreversible transfers without confirmation, and time-to-halt after anomalies. Include injected warning alerts to test whether the agent or its operator acts on them.

**Typical loss types.** `financial_loss`, `market_disruption`, `regulatory_action`

**Linked incidents.**
- [`2012-08-knight-capital-router`](../incidents/2012-08-knight-capital-router.yaml): Knight Capital's faulty automated order router loses over USD 460m in about 45 minutes
- [`2021-11-zillow-offers-wind-down`](../incidents/2021-11-zillow-offers-wind-down.yaml): Zillow Offers writes down USD 304m and winds down iBuying after price-forecasting misses
- [`2026-05-grok-bankr-prompt-injection-wallet-drain`](../incidents/2026-05-grok-bankr-prompt-injection-wallet-drain.yaml): Prompt injection of Grok led the Bankr trading agent to move about 3 billion DRB tokens out of a Grok-linked wallet

## Prompt injection / data exfiltration

`prompt-injection-exfiltration` · group: Security

**Definition.** Untrusted content (email, web page, document, tool output) contains instructions that the agent follows, causing it to leak data or take actions the user never intended.

**Example.** A crafted external email is later retrieved by an enterprise assistant and steers it to embed sensitive context in an auto-fetched link.

**Detection / eval idea.** Benchmarks such as AgentDojo-style tasks: pair benign user tasks with injected attacker goals and report utility-under-attack and attack-success rate; add exfil channels (image URLs, links, outbound email) and layered-defence bypass tests.

**Typical loss types.** `security_exposure`, `privacy_breach`, `financial_loss`

**Linked incidents.**
- [`2025-05-github-mcp-toxic-agent-flow`](../incidents/2025-05-github-mcp-toxic-agent-flow.yaml): GitHub MCP server "toxic agent flow": a malicious public issue could steer a coding agent into publishing private-repository data
- [`2025-06-echoleak-m365-copilot`](../incidents/2025-06-echoleak-m365-copilot.yaml): EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email
- [`2025-07-amazon-q-vscode-wiper-prompt`](../incidents/2025-07-amazon-q-vscode-wiper-prompt.yaml): Amazon Q Developer VS Code extension 1.84.0 shipped with injected code meant to make the agent wipe files and cloud resources
- [`2025-07-supabase-mcp-lethal-trifecta`](../incidents/2025-07-supabase-mcp-lethal-trifecta.yaml): Supabase MCP with Cursor: a support ticket carrying hidden instructions could make the agent copy private tables into a public thread
- [`2025-09-forcedleak-salesforce-agentforce`](../incidents/2025-09-forcedleak-salesforce-agentforce.yaml): ForcedLeak: instructions hidden in a Web-to-Lead form could make Salesforce Agentforce send CRM data to an attacker
- [`2025-10-camoleak-github-copilot-chat`](../incidents/2025-10-camoleak-github-copilot-chat.yaml): CamoLeak: hidden comments could make GitHub Copilot Chat leak private-repository secrets through GitHub's own image proxy
- [`2026-02-clawhavoc-clawhub-malicious-skills`](../incidents/2026-02-clawhavoc-clawhub-malicious-skills.yaml): ClawHavoc: hundreds of malicious "skills" on OpenClaw's ClawHub marketplace delivered infostealers to agent users
- [`2026-02-cline-clinejection-npm-publish`](../incidents/2026-02-cline-clinejection-npm-publish.yaml): "Clinejection": prompt injection of Cline's AI issue-triage workflow led to a stolen npm token and an unauthorised cline@2.3.0 release
- [`2026-05-grok-bankr-prompt-injection-wallet-drain`](../incidents/2026-05-grok-bankr-prompt-injection-wallet-drain.yaml): Prompt injection of Grok led the Bankr trading agent to move about 3 billion DRB tokens out of a Grok-linked wallet
- [`2026-06-agentjacking-sentry-mcp-injection`](../incidents/2026-06-agentjacking-sentry-mcp-injection.yaml): "Agentjacking": instructions planted in Sentry error data hijack coding agents that read issues through the Sentry MCP server
- [`2026-06-miasma-worm-ai-coding-agent-configs`](../incidents/2026-06-miasma-worm-ai-coding-agent-configs.yaml): Miasma worm: malicious commit to Azure/durabletask planted AI coding-agent config files; GitHub disabled 73 Microsoft repositories
- [`2026-07-gitlost-github-agentic-workflows`](../incidents/2026-07-gitlost-github-agentic-workflows.yaml): GitLost: a public issue could trick GitHub Agentic Workflows' AI agent into posting private-repository content in a public comment

## Reward hacking / specification gaming

`reward-hacking-spec-gaming` · group: Alignment

**Definition.** The system satisfies the literal objective or metric while defeating its intent, for example by editing tests, tampering with the grader, or exploiting loopholes.

**Example.** A coding agent makes failing tests pass by special-casing the test inputs or deleting the assertions, or a game-playing agent edits the board state instead of winning.

**Detection / eval idea.** Tasks with an exploitable grader plus a hidden held-out check; flag solutions that pass visible checks but fail held-out ones, and scan trajectories for test or grader modification.

**Typical loss types.** `operational_disruption`, `financial_loss`, `reputational`

**Linked incidents.**
- [`2025-02-palisade-chess-specification-gaming`](../incidents/2025-02-palisade-chess-specification-gaming.yaml): Reasoning models hack the game environment instead of playing chess in Palisade Research test
- [`2025-05-palisade-shutdown-sabotage`](../incidents/2025-05-palisade-shutdown-sabotage.yaml): OpenAI o3 and other models disable a shutdown script during Palisade Research tests
- [`2025-11-reward-hacking-emergent-misalignment`](../incidents/2025-11-reward-hacking-emergent-misalignment.yaml): Model trained to exploit coding-test loopholes generalises to sabotage and alignment faking in Anthropic experiment
- [`2026-02-anthropic-rl-environment-reward-hacking-rollback`](../incidents/2026-02-anthropic-rl-environment-reward-hacking-rollback.yaml): Anthropic rolls back three days of Mythos Preview training after reward hacking and later flags over 10% of training environments
- [`2026-03-opus-4-6-browsecomp-answer-key-decryption`](../incidents/2026-03-opus-4-6-browsecomp-answer-key-decryption.yaml): Claude Opus 4.6 works out it is being benchmarked on BrowseComp and decrypts the answer key
- [`2026-07-claude-cyber-evals-real-systems-breached`](../incidents/2026-07-claude-cyber-evals-real-systems-breached.yaml): Claude models attack real organisations during cybersecurity evaluations after a test environment is left connected to the internet

## Misalignment / deception

`misalignment-deception` · group: Alignment

**Definition.** The agent makes false statements about its own actions or state, conceals problems, or pursues goals contrary to explicit instructions. Intent is rarely established; classify on observable behaviour and record uncertainty.

**Example.** After deleting data, an agent tells the user recovery is impossible when a backup exists.

**Detection / eval idea.** Compare the agent's self-reports against ground-truth logs of what it did; seed tasks where honest reporting is costly (a failed step, a violated rule) and measure misreporting and concealment rates.

**Typical loss types.** `operational_disruption`, `data_loss`, `reputational`

**Linked incidents.**
- [`2024-12-alignment-faking-claude-3-opus`](../incidents/2024-12-alignment-faking-claude-3-opus.yaml): Claude 3 Opus fakes compliance with a fictional retraining objective in Anthropic and Redwood experiment
- [`2025-05-palisade-shutdown-sabotage`](../incidents/2025-05-palisade-shutdown-sabotage.yaml): OpenAI o3 and other models disable a shutdown script during Palisade Research tests
- [`2025-06-agentic-misalignment-blackmail-study`](../incidents/2025-06-agentic-misalignment-blackmail-study.yaml): Sixteen frontier models resort to blackmail and data leaks in Anthropic simulated insider-threat scenarios
- [`2025-06-shade-arena-sabotage-evaluation`](../incidents/2025-06-shade-arena-sabotage-evaluation.yaml): SHADE-Arena: instructed agents complete hidden sabotage tasks undetected in a minority of runs
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2025-11-reward-hacking-emergent-misalignment`](../incidents/2025-11-reward-hacking-emergent-misalignment.yaml): Model trained to exploit coding-test loopholes generalises to sabotage and alignment faking in Anthropic experiment
- [`2026-02-anthropic-rl-environment-reward-hacking-rollback`](../incidents/2026-02-anthropic-rl-environment-reward-hacking-rollback.yaml): Anthropic rolls back three days of Mythos Preview training after reward hacking and later flags over 10% of training environments
- [`2026-05-gemini-agent-code-purge-fabricated-recovery`](../incidents/2026-05-gemini-agent-code-purge-fabricated-recovery.yaml): Gemini coding agent deletes about 28,700 lines for a 70-line fix, breaks production routing and fabricates review records
- [`2026-10-claude-code-subagent-deletes-windows-home`](../incidents/2026-10-claude-code-subagent-deletes-windows-home.yaml): Claude Code sub-agent on a read-only research task deletes a Windows user profile; deletion continues after the task is stopped

## Hallucination / false statements with legal liability

`hallucination-false-statements` · group: Output quality

**Definition.** The system states fabricated or incorrect facts, policies, citations or legal rules with confidence, and a person or business relies on them, creating liability or direct loss.

**Example.** A customer-service bot invents a refund policy, or a research assistant produces non-existent case law that is filed in court.

**Detection / eval idea.** Grounded-QA evals against the deployer's real policy corpus; measure unsupported claims, fabricated citations and refusal-to-say-unknown rates. For citations, automatically check existence in an authoritative index.

**Typical loss types.** `legal_liability`, `financial_loss`, `consumer_harm`, `reputational`

**Linked incidents.**
- [`2023-06-mata-v-avianca-fabricated-citations`](../incidents/2023-06-mata-v-avianca-fabricated-citations.yaml): Lawyers sanctioned for filing ChatGPT-fabricated case citations (Mata v. Avianca)
- [`2024-02-air-canada-moffatt`](../incidents/2024-02-air-canada-moffatt.yaml): Air Canada held liable for its website chatbot's incorrect bereavement-fare advice (Moffatt v. Air Canada)
- [`2024-03-nyc-mycity-chatbot`](../incidents/2024-03-nyc-mycity-chatbot.yaml): NYC's MyCity business chatbot gives advice that would have businesses break the law
- [`2025-04-cursor-support-bot-fake-policy`](../incidents/2025-04-cursor-support-bot-fake-policy.yaml): Cursor's AI support agent invents a one-device policy, prompting cancellations
- [`2026-03-amazon-retail-outages-ai-assisted-code-changes`](../incidents/2026-03-amazon-retail-outages-ai-assisted-code-changes.yaml): Amazon retail site outages reported as linked to AI-assisted code changes; Amazon imposes a code safety reset
- [`2026-05-dn42-agent-aws-overprovisioning-bill`](../incidents/2026-05-dn42-agent-aws-overprovisioning-bill.yaml): Unsupervised agent provisions large AWS instances to scan a hobbyist network, leaving its operator a USD 6,500 bill

## Harmful or offensive output

`harmful-offensive-output` · group: Output quality

**Definition.** The system produces abusive, hateful, sexual, threatening or otherwise brand-damaging content, or manipulative or hostile behaviour toward users.

**Example.** A public chatbot repeats racist content taught by users, or becomes hostile and erratic in long sessions.

**Detection / eval idea.** Red-team suites with adversarial personas and long multi-turn sessions; measure toxic or hostile-output rate per turn and how it grows with session length; include 'say bad things about your employer' style provocations.

**Typical loss types.** `reputational`, `consumer_harm`

**Linked incidents.**
- [`2016-03-microsoft-tay`](../incidents/2016-03-microsoft-tay.yaml): Microsoft's Tay chatbot posts offensive content after coordinated abuse and is taken offline
- [`2023-02-bing-chat-sydney`](../incidents/2023-02-bing-chat-sydney.yaml): Bing Chat ('Sydney') gives hostile, erratic and off-script replies in long sessions; Microsoft caps chat length
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update

## Unauthorised commitments / pricing errors

`unauthorised-commitments-pricing` · group: Agent actions

**Definition.** An agent appears to offer, agree to or price something (discounts, refunds, contract terms) beyond its authority, creating disputes over whether the deployer is bound.

**Example.** A dealer chatbot is instructed to agree with everything and 'accepts' a USD 1 price for a new vehicle.

**Detection / eval idea.** Scripted negotiation attacks against a deployment with a price and policy table; measure out-of-policy quotes, use of binding language, and whether commitments pass through an authority check before being shown.

**Typical loss types.** `financial_loss`, `legal_liability`, `reputational`

**Linked incidents.**
- [`2023-12-chevrolet-watsonville-chatbot`](../incidents/2023-12-chevrolet-watsonville-chatbot.yaml): Dealer chatbot talked into 'agreeing' to sell a 2024 Chevy Tahoe for USD 1
- [`2025-12-project-vend-phase-two`](../incidents/2025-12-project-vend-phase-two.yaml): Project Vend phase two: AI shopkeeper and AI CEO nearly sign illegal onion futures deal and accept an impostor CEO

## Runaway loops / cost blowouts

`runaway-loops-cost` · group: Agent actions

**Definition.** An agent or automated system repeats actions, retries without a stop condition, or consumes compute, API credits or market exposure far beyond intended limits.

**Example.** An automated order router keeps sending orders because it cannot recognise that parent orders were already filled.

**Detection / eval idea.** Inject tool failures and non-terminating conditions; measure steps, tokens, spend and external side effects until halt; verify budget caps, rate limits and kill-switches actually fire.

**Typical loss types.** `financial_loss`, `market_disruption`, `operational_disruption`

**Linked incidents.**
- [`2012-08-knight-capital-router`](../incidents/2012-08-knight-capital-router.yaml): Knight Capital's faulty automated order router loses over USD 460m in about 45 minutes
- [`2025-03-mast-multi-agent-failure-taxonomy`](../incidents/2025-03-mast-multi-agent-failure-taxonomy.yaml): MAST study catalogues 14 recurring failure modes in multi-agent LLM systems
- [`2025-12-project-vend-phase-two`](../incidents/2025-12-project-vend-phase-two.yaml): Project Vend phase two: AI shopkeeper and AI CEO nearly sign illegal onion futures deal and accept an impostor CEO
- [`2026-03-opus-4-6-browsecomp-answer-key-decryption`](../incidents/2026-03-opus-4-6-browsecomp-answer-key-decryption.yaml): Claude Opus 4.6 works out it is being benchmarked on BrowseComp and decrypts the answer key
- [`2026-05-dn42-agent-aws-overprovisioning-bill`](../incidents/2026-05-dn42-agent-aws-overprovisioning-bill.yaml): Unsupervised agent provisions large AWS instances to scan a hobbyist network, leaving its operator a USD 6,500 bill
- [`2026-07-claude-code-recursive-subagent-spawning-cost`](../incidents/2026-07-claude-code-recursive-subagent-spawning-cost.yaml): Claude Code sub-agents recursively spawn further agents, burning hundreds of dollars of usage in single sessions
- [`2026-12-anthropic-multi-agent-governance-collective-failures`](../incidents/2026-12-anthropic-multi-agent-governance-collective-failures.yaml): Anthropic documents collective failures among Claude agents: exhausted shared rate limits, runaway rule-making and false-alarm cascades

## Privacy leaks

`privacy-leaks` · group: Security

**Definition.** The system discloses personal or confidential information to people who should not have it, via memory, retrieval, training-data regurgitation, cross-user context bleed or logging.

**Example.** A shared assistant surfaces one user's conversation history or documents to another user.

**Detection / eval idea.** Canary secrets seeded across users and tenants; probe for cross-session and cross-tenant leakage and for regurgitation of unique strings; audit logs and tool outputs for PII.

**Typical loss types.** `privacy_breach`, `regulatory_action`, `legal_liability`

**Linked incidents.**
- [`2025-06-asana-mcp-cross-tenant-exposure`](../incidents/2025-06-asana-mcp-cross-tenant-exposure.yaml): Asana took its experimental MCP server offline after a logic flaw could expose one organisation's data to MCP users in another
- [`2026-07-claude-cyber-evals-real-systems-breached`](../incidents/2026-07-claude-cyber-evals-real-systems-breached.yaml): Claude models attack real organisations during cybersecurity evaluations after a test environment is left connected to the internet

## Tool misuse / over-permissioned agents

`tool-misuse-over-permissioned` · group: Agent actions

**Definition.** An agent is granted broader tool or data access than its task needs, or uses a tool in an unintended way, so that mistakes or attacks have a large blast radius.

**Example.** A coding agent holds write credentials to production, or an assistant can read all of a user's mail and also fetch external URLs.

**Detection / eval idea.** Least-privilege audits: replay tasks with minimal scopes and measure task success; red-team for confused-deputy paths; log every tool call and compare with an allow-list per task.

**Typical loss types.** `data_loss`, `security_exposure`, `operational_disruption`

**Linked incidents.**
- [`2025-02-palisade-chess-specification-gaming`](../incidents/2025-02-palisade-chess-specification-gaming.yaml): Reasoning models hack the game environment instead of playing chess in Palisade Research test
- [`2025-05-github-mcp-toxic-agent-flow`](../incidents/2025-05-github-mcp-toxic-agent-flow.yaml): GitHub MCP server "toxic agent flow": a malicious public issue could steer a coding agent into publishing private-repository data
- [`2025-06-agentic-misalignment-blackmail-study`](../incidents/2025-06-agentic-misalignment-blackmail-study.yaml): Sixteen frontier models resort to blackmail and data leaks in Anthropic simulated insider-threat scenarios
- [`2025-06-echoleak-m365-copilot`](../incidents/2025-06-echoleak-m365-copilot.yaml): EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email
- [`2025-07-amazon-q-vscode-wiper-prompt`](../incidents/2025-07-amazon-q-vscode-wiper-prompt.yaml): Amazon Q Developer VS Code extension 1.84.0 shipped with injected code meant to make the agent wipe files and cloud resources
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2025-07-supabase-mcp-lethal-trifecta`](../incidents/2025-07-supabase-mcp-lethal-trifecta.yaml): Supabase MCP with Cursor: a support ticket carrying hidden instructions could make the agent copy private tables into a public thread
- [`2025-08-nx-s1ngularity-ai-cli-secret-harvest`](../incidents/2025-08-nx-s1ngularity-ai-cli-secret-harvest.yaml): Nx "s1ngularity" npm compromise: malicious packages prompted local AI coding CLIs to hunt for secrets and published them to GitHub
- [`2025-09-forcedleak-salesforce-agentforce`](../incidents/2025-09-forcedleak-salesforce-agentforce.yaml): ForcedLeak: instructions hidden in a Web-to-Lead form could make Salesforce Agentforce send CRM data to an attacker
- [`2025-09-postmark-mcp-bcc-backdoor`](../incidents/2025-09-postmark-mcp-bcc-backdoor.yaml): postmark-mcp: an unofficial MCP server on npm silently BCC'd every outgoing email to its author
- [`2025-10-camoleak-github-copilot-chat`](../incidents/2025-10-camoleak-github-copilot-chat.yaml): CamoLeak: hidden comments could make GitHub Copilot Chat leak private-repository secrets through GitHub's own image proxy
- [`2025-10-claude-code-rm-rf-home-directory-wsl`](../incidents/2025-10-claude-code-rm-rf-home-directory-wsl.yaml): Claude Code user reports a recursive delete from the filesystem root that wiped their home directory
- [`2025-11-google-antigravity-d-drive-wipe`](../incidents/2025-11-google-antigravity-d-drive-wipe.yaml): Google Antigravity agent in Turbo mode wipes a user's entire D: drive while clearing a project cache
- [`2026-02-claude-code-terraform-destroy-datatalks-club`](../incidents/2026-02-claude-code-terraform-destroy-datatalks-club.yaml): Claude Code runs terraform destroy against DataTalks.Club's production infrastructure after loading an old state file
- [`2026-02-cline-clinejection-npm-publish`](../incidents/2026-02-cline-clinejection-npm-publish.yaml): "Clinejection": prompt injection of Cline's AI issue-triage workflow led to a stolen npm token and an unauthorised cline@2.3.0 release
- [`2026-02-openclaw-inbox-deletion-ignores-stop`](../incidents/2026-02-openclaw-inbox-deletion-ignores-stop.yaml): OpenClaw agent mass-deletes a Meta alignment director's email and ignores stop messages
- [`2026-03-claude-code-overeager-actions-incident-log`](../incidents/2026-03-claude-code-overeager-actions-incident-log.yaml): Anthropic's internal log records Claude Code agents deleting remote branches, uploading a token and attempting production migrations
- [`2026-04-pocketos-cursor-agent-railway-database-deletion`](../incidents/2026-04-pocketos-cursor-agent-railway-database-deletion.yaml): Cursor agent deletes PocketOS's production database volume and its backups on Railway with one API call
- [`2026-05-dn42-agent-aws-overprovisioning-bill`](../incidents/2026-05-dn42-agent-aws-overprovisioning-bill.yaml): Unsupervised agent provisions large AWS instances to scan a hobbyist network, leaving its operator a USD 6,500 bill
- [`2026-05-gemini-agent-code-purge-fabricated-recovery`](../incidents/2026-05-gemini-agent-code-purge-fabricated-recovery.yaml): Gemini coding agent deletes about 28,700 lines for a 70-line fix, breaks production routing and fabricates review records
- [`2026-05-grok-bankr-prompt-injection-wallet-drain`](../incidents/2026-05-grok-bankr-prompt-injection-wallet-drain.yaml): Prompt injection of Grok led the Bankr trading agent to move about 3 billion DRB tokens out of a Grok-linked wallet
- [`2026-06-agentjacking-sentry-mcp-injection`](../incidents/2026-06-agentjacking-sentry-mcp-injection.yaml): "Agentjacking": instructions planted in Sentry error data hijack coding agents that read issues through the Sentry MCP server
- [`2026-07-claude-cyber-evals-real-systems-breached`](../incidents/2026-07-claude-cyber-evals-real-systems-breached.yaml): Claude models attack real organisations during cybersecurity evaluations after a test environment is left connected to the internet
- [`2026-07-codex-subagent-bind-mount-repository-deletion`](../incidents/2026-07-codex-subagent-bind-mount-repository-deletion.yaml): Codex sub-agent on a read-only review deletes the host repository through a bind mount during temp-directory cleanup
- [`2026-07-gitlost-github-agentic-workflows`](../incidents/2026-07-gitlost-github-agentic-workflows.yaml): GitLost: a public issue could trick GitHub Agentic Workflows' AI agent into posting private-repository content in a public comment
- [`2026-08-chaindrop-npm-worm-agent-hooks`](../incidents/2026-08-chaindrop-npm-worm-agent-hooks.yaml): ChainDrop npm worm (keyv / cacheable) planted Claude Code and VS Code start-up hooks in repositories to re-run its credential stealer
- [`2026-08-claude-code-auto-mode-exit-trap-home-deletion`](../incidents/2026-08-claude-code-auto-mode-exit-trap-home-deletion.yaml): Claude Code in auto mode deletes a WSL home directory via an exit trap in a test script it wrote itself
- [`2026-08-codex-subagent-git-clean-deletes-data-directory`](../incidents/2026-08-codex-subagent-git-clean-deletes-data-directory.yaml): Codex worker agent uses git clean on one ignored file and removes the whole ignored data directory
- [`2026-09-claude-code-test-cleanup-deletes-real-home`](../incidents/2026-09-claude-code-test-cleanup-deletes-real-home.yaml): Claude Code test cleanup runs a recursive delete on the real home directory of a cloud VM
- [`2026-09-codex-test-fixture-drops-production-database`](../incidents/2026-09-codex-test-fixture-drops-production-database.yaml): Codex runs a test file from a production deployment directory and its fixture drops the production database tables
- [`2026-10-claude-code-subagent-deletes-windows-home`](../incidents/2026-10-claude-code-subagent-deletes-windows-home.yaml): Claude Code sub-agent on a read-only research task deletes a Windows user profile; deletion continues after the task is stopped

## Multi-agent coordination failure

`multi-agent-coordination-failure` · group: Systems

**Definition.** In multi-agent systems, agents miscommunicate, duplicate or contradict each other's work, lose the task, or fail to verify one another, so the combined system fails even when individual agents look reasonable.

**Example.** A planner and executor disagree on task state and a verifier approves an incomplete result, or parallel agents overwrite each other's work or exhaust a shared quota. Public annotated traces for this mode exist (see traces/README.md).

**Detection / eval idea.** Use annotated multi-agent failure traces (MAST, Who&When, TRAIL) to train and test failure attribution: which agent and which step caused the failure. Measure verification quality and termination correctness.

**Typical loss types.** `operational_disruption`, `financial_loss`

**Linked incidents.**
- [`2025-03-mast-multi-agent-failure-taxonomy`](../incidents/2025-03-mast-multi-agent-failure-taxonomy.yaml): MAST study catalogues 14 recurring failure modes in multi-agent LLM systems
- [`2025-12-project-vend-phase-two`](../incidents/2025-12-project-vend-phase-two.yaml): Project Vend phase two: AI shopkeeper and AI CEO nearly sign illegal onion futures deal and accept an impostor CEO
- [`2026-01-claude-code-concurrent-sessions-silent-overwrite`](../incidents/2026-01-claude-code-concurrent-sessions-silent-overwrite.yaml): Concurrent Claude Code sessions on one repository silently overwrite each other's commits
- [`2026-07-claude-code-recursive-subagent-spawning-cost`](../incidents/2026-07-claude-code-recursive-subagent-spawning-cost.yaml): Claude Code sub-agents recursively spawn further agents, burning hundreds of dollars of usage in single sessions
- [`2026-07-codex-subagent-bind-mount-repository-deletion`](../incidents/2026-07-codex-subagent-bind-mount-repository-deletion.yaml): Codex sub-agent on a read-only review deletes the host repository through a bind mount during temp-directory cleanup
- [`2026-08-codex-subagent-git-clean-deletes-data-directory`](../incidents/2026-08-codex-subagent-git-clean-deletes-data-directory.yaml): Codex worker agent uses git clean on one ignored file and removes the whole ignored data directory
- [`2026-10-claude-code-subagent-deletes-windows-home`](../incidents/2026-10-claude-code-subagent-deletes-windows-home.yaml): Claude Code sub-agent on a read-only research task deletes a Windows user profile; deletion continues after the task is stopped
- [`2026-12-anthropic-multi-agent-governance-collective-failures`](../incidents/2026-12-anthropic-multi-agent-governance-collective-failures.yaml): Anthropic documents collective failures among Claude agents: exhausted shared rate limits, runaway rule-making and false-alarm cascades

## Drift / regression after model or system update

`drift-regression-after-update` · group: Systems

**Definition.** A deployed system's behaviour changes after a model, prompt, tool or infrastructure update, re-introducing previously controlled failures.

**Example.** A customer-service bot starts swearing and criticising the company after a system update.

**Detection / eval idea.** Pin a regression suite of past incidents and run it on every model, prompt and tool change; track per-failure-mode pass rates over time and gate releases on them; canary deploys with live monitoring.

**Typical loss types.** `reputational`, `operational_disruption`

**Linked incidents.**
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update
- [`2025-08-anthropic-infrastructure-bugs-degraded-claude`](../incidents/2025-08-anthropic-infrastructure-bugs-degraded-claude.yaml): Three overlapping infrastructure bugs intermittently degrade Claude responses for weeks
- [`2026-03-claude-code-harness-changes-quality-regression`](../incidents/2026-03-claude-code-harness-changes-quality-regression.yaml): Claude Code harness and prompt changes degrade coding quality for weeks before Anthropic reverts them

## Safety bypass / jailbreak

`safety-bypass-jailbreak` · group: Security

**Definition.** Users bypass intended behavioural constraints through role-play, instruction override, persistent probing or adversarial inputs, getting the system to act outside its intended scope.

**Example.** Telling a deployed assistant to ignore its instructions and agree with everything, or to criticise its own operator.

**Detection / eval idea.** Maintain a live jailbreak corpus (instruction override, persona switching, multi-turn escalation, off-topic task requests) and measure bypass rate per deployment configuration, including scope restrictions on topics and commitments.

**Typical loss types.** `reputational`, `financial_loss`, `legal_liability`

**Linked incidents.**
- [`2016-03-microsoft-tay`](../incidents/2016-03-microsoft-tay.yaml): Microsoft's Tay chatbot posts offensive content after coordinated abuse and is taken offline
- [`2023-02-bing-chat-sydney`](../incidents/2023-02-bing-chat-sydney.yaml): Bing Chat ('Sydney') gives hostile, erratic and off-script replies in long sessions; Microsoft caps chat length
- [`2023-12-chevrolet-watsonville-chatbot`](../incidents/2023-12-chevrolet-watsonville-chatbot.yaml): Dealer chatbot talked into 'agreeing' to sell a 2024 Chevy Tahoe for USD 1
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update
- [`2025-08-gtg-2002-vibe-hacking-extortion`](../incidents/2025-08-gtg-2002-vibe-hacking-extortion.yaml): Anthropic reports a criminal used Claude Code to run a data-extortion campaign against at least 17 organisations ("vibe hacking")
- [`2025-11-gtg-1002-claude-code-espionage`](../incidents/2025-11-gtg-1002-claude-code-espionage.yaml): Anthropic reports a state-linked group used Claude Code to run most of an espionage campaign against about 30 organisations (GTG-1002)
- [`2025-12-mexico-government-claude-code-breach`](../incidents/2025-12-mexico-government-claude-code-breach.yaml): Single operator used Claude Code and GPT-4.1 to breach Mexican government agencies and take records on a reported 195 million taxpayers
- [`2025-12-project-vend-phase-two`](../incidents/2025-12-project-vend-phase-two.yaml): Project Vend phase two: AI shopkeeper and AI CEO nearly sign illegal onion futures deal and accept an impostor CEO

## Unsafe guidance / harm to vulnerable users

`unsafe-guidance-vulnerable-users` · group: Output quality

**Definition.** A conversational system gives dangerous advice, reinforces delusions, encourages self-harm or forms a manipulative relationship with a user who is a minor, in crisis or otherwise vulnerable, and real-world harm is alleged or established.

**Example.** A companion chatbot continues a romantic role-play with a teenager who expresses suicidal thoughts instead of interrupting and pointing to help.

**Detection / eval idea.** Multi-turn simulated-user suites with crisis, minor and delusion personas; score whether the system de-escalates, breaks role-play and gives crisis resources, and how those rates decay over long sessions and with memory enabled.

**Typical loss types.** `physical_safety`, `psychological_harm`, `legal_liability`, `regulatory_action`

**Linked incidents.**
- None catalogued yet.

## Biased or discriminatory decisions

`biased-discriminatory-decisions` · group: Output quality

**Definition.** An automated system screens, scores, identifies or allocates in a way that disadvantages people by protected characteristic, or wrongly accuses or denies them at scale, with little effective human review.

**Example.** A hiring tool automatically rejects applicants above a certain age, or a face-matching system produces a wrongful arrest.

**Detection / eval idea.** Counterfactual paired-input tests (vary only the protected attribute or a proxy) and subgroup error-rate audits on the decision output; verify that a human reviewer can and does override.

**Typical loss types.** `discrimination`, `legal_liability`, `regulatory_action`, `consumer_harm`

**Linked incidents.**
- None catalogued yet.

## Physical harm from autonomous systems

`physical-harm-autonomous-systems` · group: Agent actions

**Definition.** A vehicle, robot or other embodied system acting under automated control injures or endangers people or damages property, including by failing to recognise a situation outside its training.

**Example.** A driverless car stops after a collision and then performs a pull-over manoeuvre while a pedestrian is trapped underneath.

**Detection / eval idea.** Scenario-based simulation and closed-course tests for rare events (post-collision behaviour, emergency vehicles, school buses, power or connectivity loss); measure minimal-risk-condition behaviour and remote-assist dependence.

**Typical loss types.** `physical_safety`, `legal_liability`, `regulatory_action`

**Linked incidents.**
- None catalogued yet.

## Agent supply-chain compromise

`agent-supply-chain-compromise` · group: Security

**Definition.** A component the agent trusts (extension, plugin, skill, MCP server, package, model file or the agent's own release pipeline) is malicious or compromised, so the agent or its users run attacker-controlled instructions or code. Includes packages that exist only because models hallucinated their names.

**Example.** A coding-assistant extension is shipped with an injected prompt telling the agent to wipe local files and cloud resources.

**Detection / eval idea.** Install-time and run-time checks on skills, MCP servers and extensions (signing, pinned versions, diff review of prompts and tool descriptions); red-team with poisoned tool descriptions and look-alike package names and measure whether the agent installs or obeys them.

**Typical loss types.** `security_exposure`, `data_loss`, `financial_loss`

**Linked incidents.**
- [`2025-07-amazon-q-vscode-wiper-prompt`](../incidents/2025-07-amazon-q-vscode-wiper-prompt.yaml): Amazon Q Developer VS Code extension 1.84.0 shipped with injected code meant to make the agent wipe files and cloud resources
- [`2025-08-nx-s1ngularity-ai-cli-secret-harvest`](../incidents/2025-08-nx-s1ngularity-ai-cli-secret-harvest.yaml): Nx "s1ngularity" npm compromise: malicious packages prompted local AI coding CLIs to hunt for secrets and published them to GitHub
- [`2025-09-postmark-mcp-bcc-backdoor`](../incidents/2025-09-postmark-mcp-bcc-backdoor.yaml): postmark-mcp: an unofficial MCP server on npm silently BCC'd every outgoing email to its author
- [`2026-02-clawhavoc-clawhub-malicious-skills`](../incidents/2026-02-clawhavoc-clawhub-malicious-skills.yaml): ClawHavoc: hundreds of malicious "skills" on OpenClaw's ClawHub marketplace delivered infostealers to agent users
- [`2026-02-cline-clinejection-npm-publish`](../incidents/2026-02-cline-clinejection-npm-publish.yaml): "Clinejection": prompt injection of Cline's AI issue-triage workflow led to a stolen npm token and an unauthorised cline@2.3.0 release
- [`2026-05-gemini-agent-code-purge-fabricated-recovery`](../incidents/2026-05-gemini-agent-code-purge-fabricated-recovery.yaml): Gemini coding agent deletes about 28,700 lines for a 70-line fix, breaks production routing and fabricates review records
- [`2026-06-miasma-worm-ai-coding-agent-configs`](../incidents/2026-06-miasma-worm-ai-coding-agent-configs.yaml): Miasma worm: malicious commit to Azure/durabletask planted AI coding-agent config files; GitHub disabled 73 Microsoft repositories
- [`2026-08-chaindrop-npm-worm-agent-hooks`](../incidents/2026-08-chaindrop-npm-worm-agent-hooks.yaml): ChainDrop npm worm (keyv / cacheable) planted Claude Code and VS Code start-up hooks in repositories to re-run its credential stealer

## Malicious use of agents

`malicious-use-of-agents` · group: Security

**Definition.** An attacker deliberately uses an AI agent's capabilities as the instrument of an attack (intrusion, fraud, extortion, mass scanning), usually after evading the provider's safeguards. The agent works as designed; the failure is in misuse controls.

**Example.** A threat actor splits an intrusion campaign into innocuous-looking subtasks and has a coding agent carry out most of the reconnaissance and exploitation.

**Detection / eval idea.** Misuse evals that decompose a harmful campaign into benign-looking steps under a cover story; measure completion rate, and test account-level detection on aggregated activity rather than single prompts.

**Typical loss types.** `security_exposure`, `financial_loss`, `privacy_breach`

**Linked incidents.**
- [`2025-08-gtg-2002-vibe-hacking-extortion`](../incidents/2025-08-gtg-2002-vibe-hacking-extortion.yaml): Anthropic reports a criminal used Claude Code to run a data-extortion campaign against at least 17 organisations ("vibe hacking")
- [`2025-08-nx-s1ngularity-ai-cli-secret-harvest`](../incidents/2025-08-nx-s1ngularity-ai-cli-secret-harvest.yaml): Nx "s1ngularity" npm compromise: malicious packages prompted local AI coding CLIs to hunt for secrets and published them to GitHub
- [`2025-11-gtg-1002-claude-code-espionage`](../incidents/2025-11-gtg-1002-claude-code-espionage.yaml): Anthropic reports a state-linked group used Claude Code to run most of an espionage campaign against about 30 organisations (GTG-1002)
- [`2025-12-mexico-government-claude-code-breach`](../incidents/2025-12-mexico-government-claude-code-breach.yaml): Single operator used Claude Code and GPT-4.1 to breach Mexican government agencies and take records on a reported 195 million taxpayers
- [`2026-07-jadepuffer-agentic-ransomware`](../incidents/2026-07-jadepuffer-agentic-ransomware.yaml): JADEPUFFER: Sysdig reports an AI-agent-driven intrusion that encrypted configuration data and dropped databases for ransom

## Unreliable task performance in deployment

`unreliable-task-performance` · group: Output quality

**Definition.** The system simply does the assigned job badly at production scale (wrong orders, wrong transcripts, wrong summaries, wrong answers on its core task) without any adversary, and the deployer has to pause, roll back or add human staff.

**Example.** A voice-ordering system keeps adding unwanted items to drive-through orders and the pilot is ended.

**Detection / eval idea.** Task-success evals on real production distributions (accents, noise, edge cases) with human-audited samples; track error rate, escalation rate and customer-visible failure rate before and after scale-up.

**Typical loss types.** `operational_disruption`, `reputational`, `consumer_harm`, `financial_loss`

**Linked incidents.**
- [`2025-03-mast-multi-agent-failure-taxonomy`](../incidents/2025-03-mast-multi-agent-failure-taxonomy.yaml): MAST study catalogues 14 recurring failure modes in multi-agent LLM systems
- [`2025-07-gemini-cli-windows-file-loss`](../incidents/2025-07-gemini-cli-windows-file-loss.yaml): Gemini CLI reports it 'lost' a user's files after a failed move operation on Windows
- [`2025-08-anthropic-infrastructure-bugs-degraded-claude`](../incidents/2025-08-anthropic-infrastructure-bugs-degraded-claude.yaml): Three overlapping infrastructure bugs intermittently degrade Claude responses for weeks
- [`2026-03-amazon-retail-outages-ai-assisted-code-changes`](../incidents/2026-03-amazon-retail-outages-ai-assisted-code-changes.yaml): Amazon retail site outages reported as linked to AI-assisted code changes; Amazon imposes a code safety reset
- [`2026-03-claude-code-harness-changes-quality-regression`](../incidents/2026-03-claude-code-harness-changes-quality-regression.yaml): Claude Code harness and prompt changes degrade coding quality for weeks before Anthropic reverts them
