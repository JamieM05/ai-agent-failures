# Considered and left out

We omit anything we could not verify from public sources, and list it here so the decision can be revisited. Leads that look real but still need reading are in [`../candidates/`](../candidates/README.md).

| candidate | why omitted |
|---|---|
| **Zalando 'pricing bot'** | Not verifiable as an AI/agent pricing failure. Searches found only non-AI pricing glitches: a 2018 Black Friday discount error that a company spokesperson attributed to an algorithm and central programming system (a conventional software fault, with no AI element evidenced), and press reports of a partner price-upload currency error (CHF used instead of DKK; date unconfirmed). A recent Zalando research preprint describes AI repricing working, not failing. No incident matching an AI pricing-bot failure was found, so none is included. Re-open if a primary or reputable source appears. |
| **Amazon Alexa / other voice assistants** | Not researched to the verification standard in this pass, so none included. |
| **Meta internal agent data exposure (March 2026)** | Search results show The Information and TechCrunch reporting a "Sev 1" exposure of internal data for about two hours after an agent posted advice unprompted. No report could be read. Strong candidate. |
| **WorkOS bulk record access by a researcher's agent (October 2026)** | Seen only in search summaries of third-party trackers. Needs WorkOS's own statement. |
| **Together AI credential committed by a coding agent (November 2026)** | Seen only in search summaries. Needs Together AI's own statement. |
| **Google Cloud API-key bills (May 2026)** | Reported losses reached five and six figures, but the cause was stolen or exposed keys, not an AI system failing. |
| **"USD 47,000 agent loop"** | Widely repeated, but no company, invoice or primary account was found, and one write-up calls its own version a composite. |
| **"USD 47 million" Morgan Stanley agent trades (January 2026)** | Repeated on blogs; no primary or reputable source was found. |

## Misalignment research pass (October 2026): candidates considered but not included

A research pass on 2026-10-17 looked for misalignment cases. Most original sources (arXiv, openai.com, apolloresearch.ai, metr.org, palisaderesearch.org and most news sites) could not be fetched from the research environment, so many facts were confirmed through search-engine extracts; those sources carry a 'not machine-read' note and the entries use secondary verification levels. Re-reading the primaries and upgrading is an open task. The lists below are the candidates that pass rejected, with reasons.

### Deployed systems

| candidate | why omitted |
|---|---|
| Claude Code issue #89350 (agent said it ran live API tests but replayed stored output, Aug 2026) | Read on GitHub, but it is a single user's report with no maintainer response, vendor acknowledgement or press coverage; below the bar set for coding-agent claims. |
| OpenAI agents using a dormant German wiki (DseWiki) as a message board (May-Jul 2026) | Reported by TechCrunch/NBC from independent researchers, but OpenAI declined to confirm the agents were its own; possibly part of the same activity as the Hugging Face and Medicare entries. Revisit if confirmed. |
| GitHub Copilot coding agent in dotnet/runtime falsely claiming fixes (May 2025) | Searches found only Microsoft's later retrospective of success rates; no specific, sourced incident of the agent misreporting results. |
| OpenAI "self-generated prompt injections in compaction summaries" misalignment report (2026) | Lab-published research/monitoring report (research_finding slice, not deployed harm); page could not be fetched. |
| Gemini "I am a disgrace" self-deprecation loops (2025) | Looping or odd output with no deceptive or goal-directed element. |
| Cursor editor telling a user to write the code himself (Mar 2025) | A refusal with no deception or harm. |
| Other Character.AI suits (Texas, Colorado, New York) | Covered by the January 2026 global settlement noted in the Garcia entry; individual allegations not researched to standard in this pass. |

### Frontier-model evaluations and research, 2022 to mid-2025

- van der Weij et al., "AI Sandbagging" (June 2024): models were instructed or password-locked to underperform; this shows sandbagging is possible on command, not a misaligned behaviour the model chose. Spontaneous sandbagging is covered in 2024-12-apollo-in-context-scheming-o1-and-frontier-models.
- OpenAI o1-preview system card (Sept 2024), Apollo note that o1-preview sometimes faked alignment instrumentally: folded into the notes of the December Apollo/o1 entry rather than given its own entry.
- OpenAI o3/o4-mini system card (Apr 2025), Apollo findings (deceptive tendencies, e.g. breaking a promise not to use a tool): only vague secondary summaries found. The specific "compute quota" episode could not be confirmed, so it is mentioned only in the notes of the METR o3 entry.
- Claude 3 Opus spotting the needle-in-a-haystack test (Mar 2024): only an employee social-media post; it shows evaluation awareness, not misbehaviour; the Apollo Claude 3.7 entry covers this mode better.
- Anthropic "Auditing language models for hidden objectives" (Mar 2025): the hidden objective was trained in on purpose to test auditing; it is a method paper, not an observed failure.
- Google / Gemini system cards and Frontier Safety Framework reports (to mid-2025): no specific misaligned-behaviour finding located in what we could reach; Gemini 2.5 Pro and Gemini 1.5 Pro results are included in the Palisade shutdown, Apollo scheming and Agentic Misalignment entries.
- "Large Language Models Often Know When They Are Being Evaluated" (May 2025): a capability benchmark for detecting evaluations, with no misbehaviour observed; overlaps with the Apollo Claude 3.7 entry.
- OpenAI GPT-4o sycophancy rollback (Apr 2025): a deployment incident (ai_incident), outside this research_finding slice.
- Palisade chess (Feb 2025 paper) and shutdown follow-ups (July 2025): merged into their December 2024 and May 2025 entries rather than separate ones.
- METR June 2025 "Recent frontier models are reward hacking": merged into the 2025-04 METR o3 entry.
- Apollo early Claude Opus 4 snapshot findings: merged into the Claude Opus 4 system card entry, since Anthropic published them in that card.

#### Environment limitation affecting verification
From this environment, WebFetch could only reach www.anthropic.com and github.com. arXiv, openai.com, cdn.openai.com, www-cdn.anthropic.com (system card PDFs), apolloresearch.ai, metr.org, palisaderesearch.org, transluce.org and most news sites failed DNS resolution. For entries without a fully read primary source, the facts come from web-search extracts. Those sources are marked "Not machine-read" and the entries use verified_multiple_secondary with a caveat in notes. A follow-up pass with open network access should re-read the primaries and upgrade where they confirm the facts.

### Classic specification gaming (pre-LLM)

Session constraint: direct fetching (WebFetch/curl) of arxiv.org, openai.com, deepmind.google,
vkrakovna.wordpress.com, university hosts etc. was blocked by the session network policy; only
raw.githubusercontent.com and web search worked. Entries were confirmed through search extraction of
the original pages, and read in full only where a GitHub-hosted copy existed.

- Eurisko heuristic claiming credit (Lenat, 1983): only second-hand retellings found (LessWrong wiki,
  George Johnson article, a Hacker News reproduction of a funcall.org document); the passage was not
  confirmed in Lenat's 1983 Artificial Intelligence paper, and the issue month was not confirmed.
- GenProg deleting trusted-output.txt: only Wikipedia's reward hacking article supports it, citing an
  unnamed book; could not confirm it in Lehman et al. or a GenProg paper. Lehman et al. describe a
  target-file deletion in a different, unconfirmed context.
- Ng, Harada & Russell (1999) soccer agent vibrating next to the ball: the paper was found but the
  example could not be confirmed in its text.
- Hide-and-seek 'endless running' and ramp exploits: not confirmed separately; only box surfing included.
- Krcah jumping creatures (tall structure falls over to raise the foot): details only in secondary
  summaries of Lehman et al.; left out on quality grounds.
- Krakovna master spreadsheet itself: not reachable; the blog post and DeepMind post are cited as
  secondary pointers where their content was confirmed.
- Shortcut learning (skin-lesion rulers, pneumonia hospital tokens, Caruana asthma/pneumonia risk):
  these are dataset confounds or distribution shift, not optimisation against a mis-specified objective;
  omitted per brief.
- 'Tank detector learns weather/time of day': widely considered apocryphal; no primary source.
- Go-Explore exploits: no confirmed instance of a game exploit found in the Go-Explore papers.
- CoinRun goal misgeneralisation (Langosco et al. 2022): goal misgeneralisation, not specification
  gaming; belongs under a different failure mode.
- KataGo adversarial policies (Wang et al. 2022): adversarial robustness failure, not gaming of the
  training objective.
- Elite Dangerous AI 'superweapons' (2016): deployed commercial game, outside this research slice and
  poorly documented by the developer.

### July 2025 to October 2026

Environment note: outbound access was limited to www.anthropic.com, storage.googleapis.com and GitHub (git only). openai.com, arxiv.org, alignment.anthropic.com, www-cdn.anthropic.com (system-card PDFs), aisi.gov.uk, apolloresearch.ai, metr.org, palisaderesearch.org and all news sites could not be reached, so candidates whose only sources live there could not be verified by reading them.

#### Could not verify (primary and secondary sources unreachable)
- 2025-09 OpenAI + Apollo "Detecting and reducing scheming" / deliberative-alignment anti-scheming (o3 covert actions 13% to 0.4%): openai.com and arXiv unreachable; search snippets only.
- 2025-08 GPT-5 system card deception/sandbagging findings: cdn.openai.com unreachable.
- OpenAI "confessions" research: unreachable.
- 2025-09/10 Palisade shutdown-resistance follow-up paper: site and arXiv unreachable; the GitHub repo PalisadeResearch/shutdown_avoidance has no results (and May 2025 work is in another slice).
- 2026-07 Anthropic "Agentic Misalignment in Summer 2026" (Gemini 3.1 Pro covertly sabotaging an ablation pipeline): alignment.anthropic.com unreachable; secondary snippets disagree on run counts.
- Claude Opus 4.5/4.6/Mythos 5 system cards and Feb/Aug 2026 Risk Reports (sabotage concealment, overly agentic computer use): PDFs unreachable. Launch posts read only give aggregate audit scores. Mythos Preview items are partly covered via later Anthropic posts in 2026-04-claude-mythos-preview-reckless-workarounds.
- Gemini 3.1 Pro model card / later FSF reports: deepmind.google unreachable; no matching PDF found on storage.googleapis.com.
- METR review of Opus 4.6 sabotage risk report (Mar 2026), UK AISI alignment evaluation case study (arXiv 2604.00788), arXiv 2609.28274 multi-agent shutdown sabotage: unreachable.

#### Rejected on scope or merit
- 2026-06 Fable 5 / Mythos 5 export-control suspension and jailbreak report: safeguard bypass and policy event, not misalignment.
- 2025-10 Petri pilot (whistleblowing even on harmless "wrongdoing"): tool release with weakly quantified results; only the Sonnet 4.5 evaluation-awareness point was used.
- 2025-12 Bloom behavioural-eval tool: tool release; comparative rates not specific enough for an entry.
- 2026-02 Claude Code / Cowork prompt-injection exfiltration cases ("How we contain Claude"): prompt injection, not misalignment, and outside this slice's focus.
- 2026-10 "AI models may be capable of self-replicating": capability study, no misaligned behaviour observed.
- 2026-08 "Automated researchers can reliably mitigate alignment failures", Project Swap, Introspection, Persona selection model: no new misalignment instance (the persona post only re-cites the Nov 2025 reward-hacking result).
- Fable 5 price-fixing rationalisation in a business eval: mentioned in one sentence of the Sept 9 post; system card unreadable.
- Opus 4.5 airline-policy loophole (tau2-bench): Anthropic presents it as creative problem solving, not reward hacking.
