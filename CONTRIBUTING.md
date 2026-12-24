# Contributing

Thanks for helping build the database. The bar is **verifiable and in your own words**. Small losses and near misses are welcome; thin evidence is not.

1. **Check it is a real, public incident.** Find at least one reliable public source; two or more for `verified_multiple_secondary`. A court, regulator or company statement counts as primary.
2. **Add one YAML file** in `incidents/`, named `YYYY-MM-short-name.yaml`, with `id` equal to the file name. Copy an existing entry as a template.
3. **Write in your own words.** Do not paste or closely paraphrase article text. Short quotation of a few words is fine; long quotes are rejected by the validator.
4. **Be honest about uncertainty.** Say who established the root cause (`root_cause.attribution`), give a `basis` and `confidence` for any loss figure, and use `notes` for caveats (single-source, unread pages, disputed claims). Do not guess model names.
   Fill in the `insurance` block (required except on research findings), and use `unknown` or `not_established` where sources are silent.
5. **Check it is not already here.** Search by company and month, not by file name: the same event is easily described two ways. If two entries cover separate losses from one course of events, give both the same `event_id`.
6. **Tag failure modes** using ids in `taxonomy/failure-modes.yaml`, and set `system_type` to the most agentic description the sources support.
7. **Build and validate:** `pip install -r scripts/requirements.txt`, then `python scripts/build.py && python scripts/validate.py`. Commit the regenerated index, taxonomy page and `data/` files too.
8. **Update the candidates list.** If your incident is in `candidates/candidates.yaml`, delete it there. If you have a lead but have not read the sources, add it there instead of to `incidents/`.
9. **Open a pull request** (or use the *New incident* issue template if you only have the sources).

Rights: by contributing you agree your contribution is licensed under the repository's MIT licence and that you have not copied material you do not have the right to share.
