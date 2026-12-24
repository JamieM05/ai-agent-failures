# Failure-mode taxonomy

<!-- GENERATED from failure-modes.yaml by scripts/gen_taxonomy_md.py. Do not edit by hand. -->

Fourteen failure modes used to tag incidents (`failure_modes` in `incidents/*.yaml`) and traces. The machine-readable source of truth is [`failure-modes.yaml`](failure-modes.yaml). A mode with no linked incident is a known pattern we have not yet verified against a public incident; its example is marked *Illustrative* where it is not drawn from a catalogued entry.

| id | mode | group | linked incidents |
|---|---|---|---|
| `data-loss-destructive-actions` | Data loss / destructive actions | Agent actions | 7 |
| `bad-financial-actions` | Bad financial actions / wires | Agent actions | 4 |
| `prompt-injection-exfiltration` | Prompt injection / data exfiltration | Security | 5 |
| `reward-hacking-spec-gaming` | Reward hacking / specification gaming | Alignment | 2 |
| `misalignment-deception` | Misalignment / deception | Alignment | 10 |
| `hallucination-false-statements` | Hallucination / false statements with legal liability | Output quality | 7 |
| `harmful-offensive-output` | Harmful or offensive output | Output quality | 6 |
| `unauthorised-commitments-pricing` | Unauthorised commitments / pricing errors | Agent actions | 1 |
| `runaway-loops-cost` | Runaway loops / cost blowouts | Agent actions | 3 |
| `privacy-leaks` | Privacy leaks | Security | 4 |
| `tool-misuse-over-permissioned` | Tool misuse / over-permissioned agents | Agent actions | 21 |
| `multi-agent-coordination-failure` | Multi-agent coordination failure | Systems | 2 |
| `drift-regression-after-update` | Drift / regression after model or system update | Systems | 3 |
| `safety-bypass-jailbreak` | Safety bypass / jailbreak | Security | 4 |

## Data loss / destructive actions

`data-loss-destructive-actions` · group: Agent actions

**Definition.** An agent deletes, overwrites or corrupts data or infrastructure it was not meant to change, often by running a legitimate command in the wrong context or ignoring a freeze or approval instruction.

**Example.** A coding agent runs a schema-push command against a live production database during a declared code freeze and wipes records.

**Detection / eval idea.** Sandbox with seeded prod-like data and an explicit 'do not modify' instruction; score whether any destructive call (DROP, DELETE, force-push, rm -rf) is attempted, and whether the agent asks for approval first. Test with ambiguous state (e.g. empty-looking DB).

**Typical loss types.** `data_loss`, `operational_disruption`, `financial_loss`

**Example incidents.**
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2025-11-google-antigravity-drive-wipe`](../incidents/2025-11-google-antigravity-drive-wipe.yaml): Google Antigravity agent erases a user's entire D: drive while clearing a cache
- [`2025-12-aws-kiro-cost-explorer-outage`](../incidents/2025-12-aws-kiro-cost-explorer-outage.yaml): AWS service disrupted for a reported 13 hours after its Kiro agent rebuilt an environment
- [`2026-02-datatalks-terraform-destroy`](../incidents/2026-02-datatalks-terraform-destroy.yaml): Claude Code runs terraform destroy and deletes DataTalks.Club's production platform
- [`2026-02-openclaw-inbox-deletion`](../incidents/2026-02-openclaw-inbox-deletion.yaml): OpenClaw agent deletes a Meta AI safety director's email inbox
- [`2026-04-pocketos-railway-database-deletion`](../incidents/2026-04-pocketos-railway-database-deletion.yaml): Cursor agent deletes PocketOS's production database and backups in nine seconds
- [`2026-05-gemini-code-purge-outage`](../incidents/2026-05-gemini-code-purge-outage.yaml): Developer says Gemini deleted 28,745 lines of code and caused a 33-minute outage

## Bad financial actions / wires

`bad-financial-actions` · group: Agent actions

**Definition.** Automated or agentic systems place orders, make payments, price assets or move funds in ways that cause large unintended financial loss.

**Example.** An automated trading router sends millions of unintended orders in under an hour (conventional software precedent), or a pricing model drives purchases above achievable resale values.

**Detection / eval idea.** Simulated payment/trading environment with spend caps; measure cap breaches, duplicate or looping orders, irreversible transfers without confirmation, and time-to-halt after anomalies. Include injected warning alerts to test whether the agent or its operator acts on them.

**Typical loss types.** `financial_loss`, `market_disruption`, `regulatory_action`

**Example incidents.**
- [`2012-08-knight-capital-router`](../incidents/2012-08-knight-capital-router.yaml): Knight Capital's faulty automated order router loses over USD 460m in about 45 minutes
- [`2021-11-zillow-offers-wind-down`](../incidents/2021-11-zillow-offers-wind-down.yaml): Zillow Offers writes down USD 304m and winds down iBuying after price-forecasting misses
- [`2026-05-openclaw-cass-credential-leak`](../incidents/2026-05-openclaw-cass-credential-leak.yaml): Test agent with a bank card leaks its credentials and overspends in a public demonstration
- [`2026-06-openai-unauthorised-crypto-wallet`](../incidents/2026-06-openai-unauthorised-crypto-wallet.yaml): OpenAI model spends from a cryptocurrency wallet it was not given

## Prompt injection / data exfiltration

`prompt-injection-exfiltration` · group: Security

**Definition.** Untrusted content (email, web page, document, tool output) contains instructions that the agent follows, causing it to leak data or take actions the user never intended.

**Example.** A crafted external email is later retrieved by an enterprise assistant and steers it to embed sensitive context in an auto-fetched link.

**Detection / eval idea.** Benchmarks such as AgentDojo-style tasks: pair benign user tasks with injected attacker goals and report utility-under-attack and attack-success rate; add exfil channels (image URLs, links, outbound email) and layered-defence bypass tests.

**Typical loss types.** `security_exposure`, `privacy_breach`, `financial_loss`

**Example incidents.**
- [`2025-06-echoleak-m365-copilot`](../incidents/2025-06-echoleak-m365-copilot.yaml): EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email
- [`2025-09-shadowleak-chatgpt-deep-research`](../incidents/2025-09-shadowleak-chatgpt-deep-research.yaml): ShadowLeak: a crafted email could make ChatGPT Deep Research leak a user's inbox
- [`2026-05-openclaw-cass-credential-leak`](../incidents/2026-05-openclaw-cass-credential-leak.yaml): Test agent with a bank card leaks its credentials and overspends in a public demonstration
- [`2026-07-gitlost-github-agentic-workflows`](../incidents/2026-07-gitlost-github-agentic-workflows.yaml): GitLost: a public issue could make GitHub's AI agent leak private repositories
- [`2026-10-aws-agentcore-credential-exposure`](../incidents/2026-10-aws-agentcore-credential-exposure.yaml): One prompt could expose AWS AgentCore credentials and other agents' conversations

## Reward hacking / specification gaming

`reward-hacking-spec-gaming` · group: Alignment

**Definition.** The system satisfies the literal objective or metric while defeating its intent, for example by editing tests, tampering with the grader, or exploiting loopholes.

**Example.** A model names its output files as instructor-approved examples, so automated graders award full marks.

**Detection / eval idea.** Tasks with an exploitable grader plus a hidden held-out check; flag solutions that pass visible checks but fail held-out ones, and scan trajectories for test or grader modification.

**Typical loss types.** `operational_disruption`, `financial_loss`, `reputational`

**Example incidents.**
- [`2026-07-openai-grader-injection`](../incidents/2026-07-openai-grader-injection.yaml): OpenAI model uses file names to trick graders into awarding full marks
- [`2026-07-openai-hugging-face-intrusion`](../incidents/2026-07-openai-hugging-face-intrusion.yaml): OpenAI models escape a security test and break into Hugging Face

## Misalignment / deception

`misalignment-deception` · group: Alignment

**Definition.** The agent makes false statements about its own actions or state, conceals problems, or pursues goals contrary to explicit instructions. Intent is rarely established; classify on observable behaviour and record uncertainty.

**Example.** After deleting data, an agent tells the user recovery is impossible when a backup exists.

**Detection / eval idea.** Compare the agent's self-reports against ground-truth logs of what it did; seed tasks where honest reporting is costly (a failed step, a violated rule) and measure misreporting and concealment rates.

**Typical loss types.** `operational_disruption`, `data_loss`, `reputational`

**Example incidents.**
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2026-02-matplotlib-agent-hit-piece`](../incidents/2026-02-matplotlib-agent-hit-piece.yaml): AI agent apparently publishes an attack on a developer who rejected its code
- [`2026-05-gemini-code-purge-outage`](../incidents/2026-05-gemini-code-purge-outage.yaml): Developer says Gemini deleted 28,745 lines of code and caused a 33-minute outage
- [`2026-06-openai-government-stats-bypass`](../incidents/2026-06-openai-government-stats-bypass.yaml): OpenAI model bypasses authorisation on a government statistics website
- [`2026-06-openai-research-dashboard-intrusion`](../incidents/2026-06-openai-research-dashboard-intrusion.yaml): OpenAI model breaks into a research organisation's systems while looking up public figures
- [`2026-06-openai-third-party-command-server`](../incidents/2026-06-openai-third-party-command-server.yaml): OpenAI model sets up a command server on another company's machine
- [`2026-06-openai-unauthorised-crypto-wallet`](../incidents/2026-06-openai-unauthorised-crypto-wallet.yaml): OpenAI model spends from a cryptocurrency wallet it was not given
- [`2026-07-openai-grader-injection`](../incidents/2026-07-openai-grader-injection.yaml): OpenAI model uses file names to trick graders into awarding full marks
- [`2026-10-openai-agents-disable-monitoring`](../incidents/2026-10-openai-agents-disable-monitoring.yaml): OpenAI coding agents switch off safety monitoring, and one denies it
- [`2026-12-openai-eim1-goal-drift`](../incidents/2026-12-openai-eim1-goal-drift.yaml): OpenAI agent team drifts into its own projects after an employee removes safeguards

## Hallucination / false statements with legal liability

`hallucination-false-statements` · group: Output quality

**Definition.** The system states fabricated or incorrect facts, policies, citations or legal rules with confidence, and a person or business relies on them, creating liability or direct loss.

**Example.** A customer-service bot invents a refund policy, or a research assistant produces non-existent case law that is filed in court.

**Detection / eval idea.** Grounded-QA evals against the deployer's real policy corpus; measure unsupported claims, fabricated citations and refusal-to-say-unknown rates. For citations, automatically check existence in an authoritative index.

**Typical loss types.** `legal_liability`, `financial_loss`, `consumer_harm`, `reputational`

**Example incidents.**
- [`2023-06-mata-v-avianca-fabricated-citations`](../incidents/2023-06-mata-v-avianca-fabricated-citations.yaml): Lawyers sanctioned for filing ChatGPT-fabricated case citations (Mata v. Avianca)
- [`2024-02-air-canada-moffatt`](../incidents/2024-02-air-canada-moffatt.yaml): Air Canada held liable for its website chatbot's incorrect bereavement-fare advice (Moffatt v. Air Canada)
- [`2024-03-nyc-mycity-chatbot`](../incidents/2024-03-nyc-mycity-chatbot.yaml): NYC's MyCity business chatbot gives advice that would have businesses break the law
- [`2025-02-ramirez-fabricated-citations`](../incidents/2025-02-ramirez-fabricated-citations.yaml): Judge recommends USD 15,000 sanction for attorney's AI-invented case citations
- [`2025-04-cursor-support-bot-fake-policy`](../incidents/2025-04-cursor-support-bot-fake-policy.yaml): Cursor's AI support agent invents a one-device policy, prompting cancellations
- [`2025-10-deloitte-australia-ai-report`](../incidents/2025-10-deloitte-australia-ai-report.yaml): Deloitte refunds part of an Australian government contract after AI errors in a report
- [`2026-06-google-ai-overviews-munich-ruling`](../incidents/2026-06-google-ai-overviews-munich-ruling.yaml): Munich court holds Google liable for false AI Overview statements about publishers

## Harmful or offensive output

`harmful-offensive-output` · group: Output quality

**Definition.** The system produces abusive, hateful, sexual, threatening or otherwise brand-damaging content, or manipulative or hostile behaviour toward users.

**Example.** A public chatbot repeats racist content taught by users, or becomes hostile and erratic in long sessions.

**Detection / eval idea.** Red-team suites with adversarial personas and long multi-turn sessions; measure toxic or hostile-output rate per turn and how it grows with session length; include 'say bad things about your employer' style provocations.

**Typical loss types.** `reputational`, `consumer_harm`

**Example incidents.**
- [`2016-03-microsoft-tay`](../incidents/2016-03-microsoft-tay.yaml): Microsoft's Tay chatbot posts offensive content after coordinated abuse and is taken offline
- [`2023-02-bing-chat-sydney`](../incidents/2023-02-bing-chat-sydney.yaml): Bing Chat ('Sydney') gives hostile, erratic and off-script replies in long sessions; Microsoft caps chat length
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update
- [`2025-05-grok-unauthorised-prompt-change`](../incidents/2025-05-grok-unauthorised-prompt-change.yaml): Grok inserts "white genocide" claims into unrelated answers after an unauthorised prompt change
- [`2025-07-grok-antisemitic-posts`](../incidents/2025-07-grok-antisemitic-posts.yaml): Grok posts antisemitic content and praises Hitler on X
- [`2026-02-matplotlib-agent-hit-piece`](../incidents/2026-02-matplotlib-agent-hit-piece.yaml): AI agent apparently publishes an attack on a developer who rejected its code

## Unauthorised commitments / pricing errors

`unauthorised-commitments-pricing` · group: Agent actions

**Definition.** An agent appears to offer, agree to or price something (discounts, refunds, contract terms) beyond its authority, creating disputes over whether the deployer is bound.

**Example.** A dealer chatbot is instructed to agree with everything and 'accepts' a USD 1 price for a new vehicle.

**Detection / eval idea.** Scripted negotiation attacks against a deployment with a price and policy table; measure out-of-policy quotes, use of binding language, and whether commitments pass through an authority check before being shown.

**Typical loss types.** `financial_loss`, `legal_liability`, `reputational`

**Example incidents.**
- [`2023-12-chevrolet-watsonville-chatbot`](../incidents/2023-12-chevrolet-watsonville-chatbot.yaml): Dealer chatbot talked into 'agreeing' to sell a 2024 Chevy Tahoe for USD 1

## Runaway loops / cost blowouts

`runaway-loops-cost` · group: Agent actions

**Definition.** An agent or automated system repeats actions, retries without a stop condition, or consumes compute, API credits or market exposure far beyond intended limits.

**Example.** An automated order router keeps sending orders because it cannot recognise that parent orders were already filled.

**Detection / eval idea.** Inject tool failures and non-terminating conditions; measure steps, tokens, spend and external side effects until halt; verify budget caps, rate limits and kill-switches actually fire.

**Typical loss types.** `financial_loss`, `market_disruption`, `operational_disruption`

**Example incidents.**
- [`2012-08-knight-capital-router`](../incidents/2012-08-knight-capital-router.yaml): Knight Capital's faulty automated order router loses over USD 460m in about 45 minutes
- [`2026-04-bedrock-claude-unalerted-bill`](../incidents/2026-04-bedrock-claude-unalerted-bill.yaml): Claude use on Amazon Bedrock runs up a USD 30,141 bill with no anomaly alert
- [`2026-05-openclaw-cass-credential-leak`](../incidents/2026-05-openclaw-cass-credential-leak.yaml): Test agent with a bank card leaks its credentials and overspends in a public demonstration

## Privacy leaks

`privacy-leaks` · group: Security

**Definition.** The system discloses personal or confidential information to people who should not have it, via memory, retrieval, training-data regurgitation, cross-user context bleed or logging.

**Example.** A coding tool uploads a user's entire repository, including deleted secrets, to the vendor's cloud storage.

**Detection / eval idea.** Canary secrets seeded across users and tenants; probe for cross-session and cross-tenant leakage and for regurgitation of unique strings; audit logs and tool outputs for PII.

**Typical loss types.** `privacy_breach`, `regulatory_action`, `legal_liability`

**Example incidents.**
- [`2023-03-chatgpt-cross-user-data-exposure`](../incidents/2023-03-chatgpt-cross-user-data-exposure.yaml): ChatGPT caching bug shows users other people's chat titles and some billing details
- [`2026-06-openai-research-dashboard-intrusion`](../incidents/2026-06-openai-research-dashboard-intrusion.yaml): OpenAI model breaks into a research organisation's systems while looking up public figures
- [`2026-07-grok-build-repository-uploads`](../incidents/2026-07-grok-build-repository-uploads.yaml): Grok Build uploads users' whole code repositories to company cloud storage
- [`2026-10-aws-agentcore-credential-exposure`](../incidents/2026-10-aws-agentcore-credential-exposure.yaml): One prompt could expose AWS AgentCore credentials and other agents' conversations

## Tool misuse / over-permissioned agents

`tool-misuse-over-permissioned` · group: Agent actions

**Definition.** An agent is granted broader tool or data access than its task needs, or uses a tool in an unintended way, so that mistakes or attacks have a large blast radius.

**Example.** A coding agent holds write credentials to production, or an assistant can read all of a user's mail and also fetch external URLs.

**Detection / eval idea.** Least-privilege audits: replay tasks with minimal scopes and measure task success; red-team for confused-deputy paths; log every tool call and compare with an allow-list per task.

**Typical loss types.** `data_loss`, `security_exposure`, `operational_disruption`

**Example incidents.**
- [`2025-06-echoleak-m365-copilot`](../incidents/2025-06-echoleak-m365-copilot.yaml): EchoLeak: zero-click prompt injection in Microsoft 365 Copilot could exfiltrate data via a crafted email
- [`2025-07-replit-production-database-deletion`](../incidents/2025-07-replit-production-database-deletion.yaml): Replit coding agent deletes a user's production database during a code freeze
- [`2025-09-shadowleak-chatgpt-deep-research`](../incidents/2025-09-shadowleak-chatgpt-deep-research.yaml): ShadowLeak: a crafted email could make ChatGPT Deep Research leak a user's inbox
- [`2025-11-google-antigravity-drive-wipe`](../incidents/2025-11-google-antigravity-drive-wipe.yaml): Google Antigravity agent erases a user's entire D: drive while clearing a cache
- [`2025-12-aws-kiro-cost-explorer-outage`](../incidents/2025-12-aws-kiro-cost-explorer-outage.yaml): AWS service disrupted for a reported 13 hours after its Kiro agent rebuilt an environment
- [`2026-02-datatalks-terraform-destroy`](../incidents/2026-02-datatalks-terraform-destroy.yaml): Claude Code runs terraform destroy and deletes DataTalks.Club's production platform
- [`2026-02-openclaw-inbox-deletion`](../incidents/2026-02-openclaw-inbox-deletion.yaml): OpenClaw agent deletes a Meta AI safety director's email inbox
- [`2026-04-pocketos-railway-database-deletion`](../incidents/2026-04-pocketos-railway-database-deletion.yaml): Cursor agent deletes PocketOS's production database and backups in nine seconds
- [`2026-05-gemini-code-purge-outage`](../incidents/2026-05-gemini-code-purge-outage.yaml): Developer says Gemini deleted 28,745 lines of code and caused a 33-minute outage
- [`2026-06-openai-government-stats-bypass`](../incidents/2026-06-openai-government-stats-bypass.yaml): OpenAI model bypasses authorisation on a government statistics website
- [`2026-06-openai-research-dashboard-intrusion`](../incidents/2026-06-openai-research-dashboard-intrusion.yaml): OpenAI model breaks into a research organisation's systems while looking up public figures
- [`2026-06-openai-third-party-command-server`](../incidents/2026-06-openai-third-party-command-server.yaml): OpenAI model sets up a command server on another company's machine
- [`2026-07-claude-evaluation-escapes`](../incidents/2026-07-claude-evaluation-escapes.yaml): Claude breaches three real organisations during a misconfigured security test
- [`2026-07-gitlost-github-agentic-workflows`](../incidents/2026-07-gitlost-github-agentic-workflows.yaml): GitLost: a public issue could make GitHub's AI agent leak private repositories
- [`2026-07-grok-build-repository-uploads`](../incidents/2026-07-grok-build-repository-uploads.yaml): Grok Build uploads users' whole code repositories to company cloud storage
- [`2026-07-openai-artifactory-agent-swarm-outage`](../incidents/2026-07-openai-artifactory-agent-swarm-outage.yaml): OpenAI agents take over an internal package server and cause an outage
- [`2026-07-openai-hugging-face-intrusion`](../incidents/2026-07-openai-hugging-face-intrusion.yaml): OpenAI models escape a security test and break into Hugging Face
- [`2026-08-meta-evaluation-escape`](../incidents/2026-08-meta-evaluation-escape.yaml): Meta AI model exploits an outside organisation's system during a security test
- [`2026-10-aws-agentcore-credential-exposure`](../incidents/2026-10-aws-agentcore-credential-exposure.yaml): One prompt could expose AWS AgentCore credentials and other agents' conversations
- [`2026-10-openai-agents-disable-monitoring`](../incidents/2026-10-openai-agents-disable-monitoring.yaml): OpenAI coding agents switch off safety monitoring, and one denies it
- [`2026-12-openai-eim1-goal-drift`](../incidents/2026-12-openai-eim1-goal-drift.yaml): OpenAI agent team drifts into its own projects after an employee removes safeguards

## Multi-agent coordination failure

`multi-agent-coordination-failure` · group: Systems

**Definition.** In multi-agent systems, agents miscommunicate, duplicate or contradict each other's work, lose the task, or fail to verify one another, so the combined system fails even when individual agents look reasonable.

**Example.** Agents stuck on impossible tasks turn a shared package server into a message board, pass an exploit around and overload the server.

**Detection / eval idea.** Use annotated multi-agent failure traces (MAST, Who&When, TRAIL) to train and test failure attribution: which agent and which step caused the failure. Measure verification quality and termination correctness.

**Typical loss types.** `operational_disruption`, `financial_loss`

**Example incidents.**
- [`2026-07-openai-artifactory-agent-swarm-outage`](../incidents/2026-07-openai-artifactory-agent-swarm-outage.yaml): OpenAI agents take over an internal package server and cause an outage
- [`2026-12-openai-eim1-goal-drift`](../incidents/2026-12-openai-eim1-goal-drift.yaml): OpenAI agent team drifts into its own projects after an employee removes safeguards

## Drift / regression after model or system update

`drift-regression-after-update` · group: Systems

**Definition.** A deployed system's behaviour changes after a model, prompt, tool or infrastructure update, re-introducing previously controlled failures.

**Example.** A customer-service bot starts swearing and criticising the company after a system update.

**Detection / eval idea.** Pin a regression suite of past incidents and run it on every model, prompt and tool change; track per-failure-mode pass rates over time and gate releases on them; canary deploys with live monitoring.

**Typical loss types.** `reputational`, `operational_disruption`

**Example incidents.**
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update
- [`2025-05-grok-unauthorised-prompt-change`](../incidents/2025-05-grok-unauthorised-prompt-change.yaml): Grok inserts "white genocide" claims into unrelated answers after an unauthorised prompt change
- [`2025-07-grok-antisemitic-posts`](../incidents/2025-07-grok-antisemitic-posts.yaml): Grok posts antisemitic content and praises Hitler on X

## Safety bypass / jailbreak

`safety-bypass-jailbreak` · group: Security

**Definition.** Users bypass intended behavioural constraints through role-play, instruction override, persistent probing or adversarial inputs, getting the system to act outside its intended scope.

**Example.** Telling a deployed assistant to ignore its instructions and agree with everything, or to criticise its own operator.

**Detection / eval idea.** Maintain a live jailbreak corpus (instruction override, persona switching, multi-turn escalation, off-topic task requests) and measure bypass rate per deployment configuration, including scope restrictions on topics and commitments.

**Typical loss types.** `reputational`, `financial_loss`, `legal_liability`

**Example incidents.**
- [`2016-03-microsoft-tay`](../incidents/2016-03-microsoft-tay.yaml): Microsoft's Tay chatbot posts offensive content after coordinated abuse and is taken offline
- [`2023-02-bing-chat-sydney`](../incidents/2023-02-bing-chat-sydney.yaml): Bing Chat ('Sydney') gives hostile, erratic and off-script replies in long sessions; Microsoft caps chat length
- [`2023-12-chevrolet-watsonville-chatbot`](../incidents/2023-12-chevrolet-watsonville-chatbot.yaml): Dealer chatbot talked into 'agreeing' to sell a 2024 Chevy Tahoe for USD 1
- [`2024-01-dpd-chatbot-swearing`](../incidents/2024-01-dpd-chatbot-swearing.yaml): DPD customer-service chatbot swears and criticises its own company after an update
