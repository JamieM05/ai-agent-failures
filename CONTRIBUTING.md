# Contributing

Thanks for helping build the database. The bar is **verifiable and in your own words**.

1. **Check it is a real, public incident.** Find at least one reliable public source; two or more for `verified_multiple_secondary`. A court, regulator or company statement counts as primary.
2. **Add one YAML file** in `incidents/`, named `YYYY-MM-short-name.yaml`, with `id` equal to the file name. Copy an existing entry as a template.
3. **Write in your own words.** Do not paste or closely paraphrase article text. Short quotation of a few words is fine; long quotes are rejected by the validator.
4. **Be honest about uncertainty.** Say who established the root cause (`root_cause.attribution`), give a `basis` and `confidence` for any loss figure, and use `notes` for caveats (single-source, unread pages, disputed claims). Do not guess model names.
5. **Tag failure modes** using ids in `taxonomy/failure-modes.yaml`. Set `system_type` to the most agentic description the sources support.
6. **Build and validate:** `pip install -r scripts/requirements.txt`, then `python scripts/build.py && python scripts/validate.py`. The build regenerates the index, the taxonomy page and the exports in `data/`; commit those too.
7. **Check the candidates list.** If your incident is in `candidates/candidates.yaml`, delete it from there. If you have a lead but have not read the sources, add it there instead of to `incidents/`.
8. **Open a pull request** (or use the *New incident* issue template if you only have the sources).

Rights: by contributing you agree your contribution is licensed under the repository's MIT licence and that you have not copied material you do not have the right to share.
