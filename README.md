# ai-agent-failures

A curated database of known AI and agent failures: failure modes, incidents and traces, each verified from public sources, plus a list of known leads that still need verifying.

It is the seed corpus for an **agent-failure eval and insurance data business**: a structured, source-linked record of how AI systems and autonomous agents go wrong, what it cost, and how it could have been detected.

> **Status: v0.2.** A small verified set and a larger list of unverified leads. Current counts are in the generated index at [`incidents/README.md`](incidents/README.md) and in [`candidates/`](candidates/README.md). See [Coverage](#coverage-and-completeness) and [Status and roadmap](#status-and-roadmap).

## Purpose

- **Evals:** turn real failures into repeatable tests. Each failure mode in [`taxonomy/`](taxonomy/failure-modes.md) carries a detection/eval idea, and [`traces/`](traces/README.md) defines a format for step-level agent traces.
- **Insurance and risk data:** give underwriters and risk teams consistent fields for severity, harm type, loss estimate (with basis and confidence), outcome and root cause, each tied to public sources.
- **A shared vocabulary:** one failure-mode taxonomy used across incidents, traces and evals.

## Repository layout

```
README.md                 this file
LICENSE                   MIT (code and curation)
CONTRIBUTING.md           how to add or correct an entry
incidents/                one YAML file per verified incident + incidents/README.md (generated index, statistics)
candidates/               candidates.yaml: unverified leads found by search, waiting for someone to read the sources
data/                     incidents.jsonl and incidents.csv, generated flat exports of incidents/
taxonomy/                 failure-modes.yaml (source of truth) and failure-modes.md (generated)
traces/                   JSONL trace format, a synthetic example, and pointers to public trace sets
schema/                   incident.schema.json, trace.schema.json, and schema/README.md (severity scale etc.)
scripts/                  build.py (regenerates index, taxonomy page, exports), validate.py
.github/                  new-incident issue template; CI workflow running build.py and validate.py
```

## Entry schema (summary)

Each file in `incidents/` is one YAML record validated against [`schema/incident.schema.json`](schema/incident.schema.json). Key fields:

| field | meaning |
|---|---|
| `id`, `title`, `date`, `date_precision` | stable slug (`YYYY-MM-name`), headline, and date with its precision (year / month / day) |
| `category` | `ai_incident` (failed in real use), `research_finding` (shown in a controlled evaluation or red-team), `precedent_ml` (non-agentic ML) or `precedent_non_ai` (conventional software kept as an analogy) |
| `system_type` | how agentic the system was: `chatbot`, `tool_using_assistant`, `autonomous_agent`, `embodied_autonomous_system`, `ml_model`, `conventional_software` |
| `model_or_agent`, `vendor_or_deployer`, `sector` | what failed and who deployed it |
| `summary`, `what_happened` | short factual descriptions **in our own words** |
| `failure_modes[]` | ids from the taxonomy |
| `severity` (1-5), `harm_types[]` | rubric in [`schema/README.md`](schema/README.md) |
| `loss_estimate` (optional) | `amount`, `currency`, `basis`, `confidence` |
| `outcome`, `root_cause` | what happened next, and who established the cause (court/regulator, vendor, third party) |
| `source_urls[]` | each with title, publisher, type and `accessed` date |
| `verification_status`, `notes`, `contributor` | provenance |

Run `pip install -r scripts/requirements.txt`, then `python scripts/build.py && python scripts/validate.py` to regenerate the derived files and check everything.

## How to contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: open an issue with the new-incident template or a pull request adding one YAML file, with real sources, our-own-words text, and a passing `scripts/validate.py`.

## Verifiability rule

**Every entry must be verifiable from public sources.** If a claim cannot be traced to a linked public source (court record, regulator or company statement, research paper, or reputable reporting), it does not go in. Rumours, anecdotes and "someone told me" incidents are listed as omitted candidates in [`incidents/README.md`](incidents/README.md), not as entries. Leads that look real but whose sources nobody has read yet go in [`candidates/`](candidates/README.md), which is explicitly not data. Where the only source is the affected party's own account, or a page we could not read in full, the entry says so in `notes` and uses a weaker `verification_status`.

## Licence note

- **Code and curation** (scripts, schemas, taxonomy, structure, our summaries and annotations) are released under the [MIT licence](LICENSE).
- **Source articles remain the property of their publishers.** Entries link to sources and contain only short factual summaries in our own words. Report text is not copied here; please do not add it.
- **Third-party trace datasets** referenced in [`traces/README.md`](traces/README.md) keep their own licences. We link to them; we do not redistribute them.

## Coverage and completeness

No list of AI failures is complete, and this one does not claim to be. Three things limit it:

- **Most failures are never published.** Companies disclose incidents when a court, regulator, journalist or angry customer forces it. What is public skews towards consumer-facing chatbots, lawsuits and security research, and away from internal agent failures.
- **Verification is the bottleneck, not discovery.** Finding a lead takes a search; an entry needs someone to read the sources and write it up carefully. The gap between the two is the candidates list.
- **Scope is a choice.** The focus is failures of LLM systems and agents. Older machine-learning and conventional-software failures are included only as labelled precedents.

For breadth, use this alongside the general trackers: the [AI Incident Database](https://incidentdatabase.ai), the [OECD AI Incidents and Hazards Monitor](https://oecd.ai/en/incidents) and the [AIAAIC Repository](https://www.aiaaic.org/aiaaic-repository). What this repository adds is a failure-mode taxonomy aimed at agents, `system_type` to isolate agentic failures, loss and root-cause fields with stated confidence, and a strict read-the-source rule.

## Status and roadmap

**Now (v0.2):** see the generated statistics in [`incidents/README.md`](incidents/README.md). The 2026-12 update added the `system_type` field, the `research_finding` category, six failure modes (20 in total), the build script and CI, and the candidates list. That update ran with restricted network access: it could search the web but could open pages only on a few hosts (mainly github.com and anthropic.com). So its new verified entries lean on vendor postmortems, lab publications and first-person GitHub issue reports, many are `verified_single_secondary`, and everything whose sources could not be read was filed as a candidate. Read each entry's `notes` before relying on it.

**Next:**
- Work through [`candidates/candidates.yaml`](candidates/candidates.yaml): read the sources and promote each lead to a verified entry or drop it.
- Cover the failure modes that still have no verified incident (see the table in [`taxonomy/failure-modes.md`](taxonomy/failure-modes.md)).
- Cross-reference entries to AI Incident Database and OECD monitor ids.
- Import and normalise a small sample of public traces into `traces/` (respecting their licences) and link them to incidents.
- Add automated link-checking.
- Add loss-estimate guidance for insurance use (basis conventions, currency normalisation).
