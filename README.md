# ai-agent-failures

A curated, comprehensive database of known AI and agent failures: every known failure mode, incident and trace we can verify from public sources.

It is the seed corpus for an **agent-failure eval and insurance data business**: a structured, source-linked record of how AI systems and autonomous agents go wrong, what it cost, and how it could have been detected.

> **Status: v0.3, reviewed 24 December 2026.** 143 entries: 90 AI incidents, 2 precedents and 51 laboratory findings, with a 23-mode taxonomy, schemas, a validator and flat exports. Many entries rest on one source and are marked as such. See [Status and roadmap](#status-and-roadmap).

## Purpose

- **Evals:** turn real failures into repeatable tests. Each failure mode in [`taxonomy/`](taxonomy/failure-modes.md) carries a detection/eval idea, and [`traces/`](traces/README.md) defines a format for step-level agent traces.
- **Insurance and risk data:** give underwriters and risk teams consistent fields for severity, harm type, loss estimate (with basis and confidence), responsible party, first- or third-party loss, recovery, outcome and root cause, each tied to public sources.
- **A shared vocabulary:** one failure-mode taxonomy used across incidents, traces and evals.

## Repository layout

```
README.md                 this file
LICENSE                   MIT (code and curation)
CONTRIBUTING.md           how to add or correct an entry
incidents/                one YAML file per entry + README.md (generated index, statistics) and omitted.md (what was left out, and why)
candidates/               candidates.yaml: unverified leads whose sources nobody has read yet. Not data
data/                     incidents.jsonl and incidents.csv: generated flat exports
taxonomy/                 failure-modes.yaml (source of truth) and failure-modes.md (generated)
traces/                   JSONL trace format, a synthetic example, and pointers to public trace sets
schema/                   incident.schema.json, trace.schema.json, and schema/README.md (severity scale etc.)
scripts/                  build.py (regenerates index, taxonomy page and exports), validate.py
.github/                  new-incident issue template; CI workflow running build.py and validate.py
```

## Entry schema (summary)

Each file in `incidents/` is one YAML record validated against [`schema/incident.schema.json`](schema/incident.schema.json). Key fields:

| field | meaning |
|---|---|
| `id`, `title`, `date`, `date_precision` | stable slug (`YYYY-MM-name`), headline, and date with its precision (year / month / day) |
| `category` | `ai_incident`, `research_finding` (seen in a test, nobody harmed), `precedent_ml` (non-agentic ML) or `precedent_non_ai` (conventional software kept as an analogy) |
| `system_type` | how agentic it was: `chatbot`, `tool_using_assistant`, `autonomous_agent`, `embodied_autonomous_system`, `ml_model`, `conventional_software` |
| `event_id` (optional) | shared by entries describing separate losses from one course of events; count them once |
| `model_or_agent`, `vendor_or_deployer`, `sector` | what failed and who deployed it |
| `summary`, `what_happened` | short factual descriptions **in our own words** |
| `failure_modes[]` | ids from the taxonomy |
| `severity` (1-5), `harm_types[]` | rubric in [`schema/README.md`](schema/README.md) |
| `loss_estimate` (optional) | `amount`, `currency`, `basis`, `confidence` |
| `insurance` | responsible party, basis of liability, first- or third-party loss, who bore it, and recovery. Required except on research findings |
| `outcome`, `root_cause` | what happened next, and who established the cause (court/regulator, vendor, third party) |
| `source_urls[]` | each with title, publisher, type and `accessed` date |
| `verification_status`, `notes`, `contributor` | provenance |

Run `pip install -r scripts/requirements.txt`, then `python scripts/build.py && python scripts/validate.py` to regenerate the derived files and check everything.

## How to contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: open an issue with the new-incident template or a pull request adding one YAML file, with real sources, our-own-words text, and a passing `scripts/validate.py`.

## What counts as a failure

The bar for *failure* is deliberately low, because insurers need near misses and small losses as well as headline events. Minor incidents, disclosed vulnerabilities with no known exploitation, and failures inside AI labs all qualify; `severity` separates them. The bar for *evidence* is unchanged: see below. Attackers using an agent as their tool are included under the `malicious-use-of-agents` mode, because the misuse controls failed; filter them out if your policy wording excludes them.

This is not a random sample. Incidents that were published, dramatic or voluntarily disclosed are over-represented, so counts here must not be used as claim frequencies. A frequency also needs an exposure base, such as the number of agents running and for how long, which nobody publishes.

Before counting or pricing, drop `research_finding` entries, count entries that share an `event_id` once, and check how many sources were read.

## Verifiability rule

**Every entry must be verifiable from public sources.** If a claim cannot be traced to a linked public source (court record, regulator or company statement, research paper, or reputable reporting), it does not go in. Rumours, anecdotes and "someone told me" incidents are listed in [`incidents/omitted.md`](incidents/omitted.md), not as entries. Leads whose sources nobody has read yet go in [`candidates/`](candidates/README.md). Where the only source is the affected party's own account, or a page we could not read in full, the entry says so in `notes` and uses a weaker `verification_status`.

## Licence note

- **Code and curation** (scripts, schemas, taxonomy, structure, our summaries and annotations) are released under the [MIT licence](LICENSE).
- **Source articles remain the property of their publishers.** Entries link to sources and contain only short factual summaries in our own words. Report text is not copied here; please do not add it.
- **Third-party trace datasets** referenced in [`traces/README.md`](traces/README.md) keep their own licences. We link to them; we do not redistribute them.

## Status and roadmap

**Now (v0.3):** three parallel updates combined into one, with one entry per event. Current counts by severity, liability, recovery and verification level are generated in [`incidents/README.md`](incidents/README.md). `physical-harm-autonomous-systems` and `biased-discriminatory-decisions` have no verified incident yet; their leads are in [`candidates/`](candidates/README.md).

**Next:**
- Open the sources for incidents where none was read (`read` is 0 in the index), starting with the severity 5 lawsuits.
- Find second or primary sources for single-source entries.
- Work through [`candidates/candidates.yaml`](candidates/candidates.yaml): promote each lead or drop it.
- Add more incidents with quantified losses, and guidance on loss estimates (basis, currency conversion).
- Import and normalise a small sample of public traces into `traces/` (respecting their licences) and link them to incidents.
- Add automated link-checking.
