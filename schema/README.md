# Schema

- [`incident.schema.json`](incident.schema.json): JSON Schema (draft 2020-12) for files in `incidents/*.yaml`.
- [`trace.schema.json`](trace.schema.json): JSON Schema for one line of a trace `.jsonl` file (see [`../traces/README.md`](../traces/README.md)).

`scripts/validate.py` checks these schemas plus extra rules the schema cannot express (id equals file name, date precision, failure-mode ids exist in the taxonomy, taxonomy and incident links agree, source-count rules, research-finding rules). It also warns when two incidents close in time cite the same page.

## Incident fields

| field | required | notes |
|---|---|---|
| `id` | yes | `YYYY-MM-slug`; equals file name |
| `title` | yes | headline |
| `date`, `date_precision` | yes | `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, matched by `year`/`month`/`day`. Use the incident date, or first public report if the incident date is unknown |
| `category` | yes | `ai_incident`, `research_finding` (see below), `precedent_ml`, `precedent_non_ai` |
| `system_type` | yes | how agentic the system was, see below |
| `event_id` | no | shared by entries that record separate losses from one continuous course of events. Count them once when counting occurrences |
| `model_or_agent`, `vendor_or_deployer`, `sector` | yes | `sector` is a free-form snake_case label |
| `summary` | yes | 1-3 sentences, our own words |
| `what_happened` | yes | factual narrative, our own words |
| `failure_modes[]` | yes | taxonomy ids |
| `severity` | yes | 1-5, see below |
| `harm_types[]` | yes | financial_loss, data_loss, privacy_breach, security_exposure, reputational, legal_liability, regulatory_action, consumer_harm, physical_safety, psychological_harm, discrimination, market_disruption, operational_disruption, misinformation, no_realised_harm (research findings only) |
| `loss_estimate` | no | `amount`, `currency` (ISO 4217), `basis`, `confidence` (high / medium / low) |
| `insurance` | yes, except research findings | `responsible_party`, `liability_basis`, `loss_type`, `loss_bearer`, `recovery`, `recovery_detail`; see below |
| `outcome` | yes | `types[]` (enum) and `description` |
| `root_cause` | yes | `attribution` (`court_or_regulator_finding`, `vendor_stated`, `third_party_analysis`, `unknown`) and `description` |
| `source_urls[]` | yes | each: `url`, `title`, `publisher`, `source_type`, `accessed` (YYYY-MM-DD), optional `note` |
| `verification_status` | yes | see below |
| `notes` | no | caveats and context |
| `contributor` | yes | who added it |

### Insurance block

Records what the sources say about who answered for the failure and who carried the loss. It is not legal advice or an opinion on cover.

| field | values |
|---|---|
| `liability_basis` | `court_or_regulator_finding`; `admitted` (the party publicly accepted that its system or conduct was the cause, which is not an admission of legal liability); `disputed`; `not_established` |
| `loss_type` | `first_party` (the deployer or user of the system), `third_party` (someone else), `both`, `none_realised` |
| `recovery` | `full`, `partial`, `none`, `not_applicable`, `unknown`. Covers restored data and service as well as money; `recovery_detail` says which |

### System type

`system_type` lets you separate true agent failures from chatbot and model failures. Pick the most agentic description the sources support.

| value | meaning |
|---|---|
| `chatbot` | Text or voice in, text or voice out. No tools, no actions. |
| `tool_using_assistant` | An LLM with retrieval, tools or data access that acts within a user's turn (enterprise copilots, search assistants). |
| `autonomous_agent` | Plans and takes multi-step actions with real side effects (coding agents, browser agents, autonomous bots). |
| `embodied_autonomous_system` | Vehicles and robots. |
| `ml_model` | Predictive, classifier or generative model with no agent loop. |
| `conventional_software` | Not AI; only used with `precedent_non_ai`. |

### Research findings

`research_finding` covers behaviour seen in a controlled setting and published, such as a model gaming its reward or resisting shutdown in a test. If a real system, company or person was affected, or real work was lost, it is an `ai_incident`, even if it began in a test.

- `severity` is 1, `harm_types` is `[no_realised_harm]` and there is no `insurance` block. The validator enforces this, because severity rates realised impact.
- The original publication is the primary source: `company` for a lab's own post, `research` for a paper or the researchers' repository. `verified_primary` needs one that was read.
- Say in `notes` whether the setup was designed to provoke the behaviour, and how often it occurred.

### Severity scale (1-5)

Severity rates the **realised or officially established impact** of the incident, not the worst case that could have happened. For a vulnerability disclosed with no known exploitation, cap at 3. For an undecided lawsuit, rate the harm that is not in dispute (for example a death) and say in `notes` that causation is alleged, not established.

| level | label | meaning |
|---|---|---|
| 1 | Minor | Embarrassing or trivial; no real loss, no one relied on the output. Quickly removed or fixed. |
| 2 | Moderate | Public reputational damage, user confusion or a feature withdrawn; no significant quantified loss or liability. |
| 3 | Significant | Concrete harm to a person or organisation: a legal ruling or sanction, data loss (recoverable), compensation, or low-to-mid six-figure cost. |
| 4 | Major | Large financial loss (roughly USD 1m-100m), significant regulatory action, or unrecovered large-scale data or privacy harm. |
| 5 | Severe | Extreme impact: loss above roughly USD 100m, threat to a firm's survival, systemic market disruption, or loss of life / serious physical injury. |

### Verification status

| value | meaning |
|---|---|
| `verified_primary` | A primary source (court record, regulator document, or the deployer's own statement) was read and supports the core facts. Needs at least one `court_or_regulator` or `company` source. |
| `verified_multiple_secondary` | Two or more independent reputable secondary sources support the core facts; no primary source (or the primary source is only the deployer's own brief statement). |
| `verified_single_secondary` | One reputable source supports the core facts. Treat as provisional. |
| `unverified` | Reserved for drafts; not accepted into the main set. |

A source marked in `notes` or the source `note` as "not machine-read" was identified through search results rather than read in full; the entry's facts must still be supported by sources that were read.
