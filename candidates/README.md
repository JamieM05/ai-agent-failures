# Candidates pending verification

[`candidates.yaml`](candidates.yaml) is a **lead list, not data**. Each item was found through web search on the date in the file's `found` field. The linked pages were **not opened and read**, so nothing here meets the repository's verifiability rule and nothing here should be cited, counted or used for evals or pricing.

It exists so that leads are not lost, and so the gap between what is known to exist and what has been verified is visible.

## Fields

| field | meaning |
|---|---|
| `id` | proposed incident id (`YYYY-MM-slug`; `00` for an unknown month) |
| `title`, `date` | working headline and best-known date |
| `system_type`, `suggested_failure_modes` | provisional tags using the incident schema's values |
| `claims` | what search-result summaries said. Unverified, and may be wrong |
| `open_questions` | conflicts between sources and things to settle when reading them |
| `urls` | URLs returned by search. Not opened |

## Promoting a candidate

1. Open and read the sources. Resolve the `open_questions`.
2. Write `incidents/<id>.yaml` following [`../schema/README.md`](../schema/README.md), in your own words, with only facts the sources support.
3. Delete the item from `candidates.yaml`.
4. Run `python scripts/build.py && python scripts/validate.py`.

`scripts/validate.py` checks that candidate ids are unique, do not collide with a verified incident, and use known failure-mode ids.
