#!/usr/bin/env python3
"""Regenerate everything derived from incidents/*.yaml and taxonomy/failure-modes.yaml.

Usage:  python scripts/build.py

Writes:
  taxonomy/failure-modes.yaml   example_incidents lists re-synced from incident tags (rest untouched)
  taxonomy/failure-modes.md     human-readable taxonomy
  incidents/README.md           the index and statistics between the GENERATED markers
  data/incidents.jsonl, .csv    flat exports for analysis

Run it after adding or editing an incident, then run scripts/validate.py.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TAX = ROOT / "taxonomy/failure-modes.yaml"


class L(yaml.SafeLoader):
    """SafeLoader that keeps ISO dates as strings."""


L.yaml_implicit_resolvers = {
    k: [(t, r) for t, r in v if t != "tag:yaml.org,2002:timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=L)


def sync_taxonomy(incidents):
    """Rewrite each mode's example_incidents block in place, keeping hand-written formatting."""
    text = TAX.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^(?=- id: )", text)
    out = [blocks[0]]
    for b in blocks[1:]:
        mid = re.match(r"- id: (\S+)", b).group(1)
        tagged = sorted(i["id"] for i in incidents if mid in i["failure_modes"])
        new = "  example_incidents: []\n" if not tagged else "  example_incidents:\n" + "".join(f"  - {i}\n" for i in tagged)
        b, n = re.subn(r"(?m)^  example_incidents:.*\n(?:  - .*\n)*", new, b)
        assert n == 1, f"{mid}: expected one example_incidents block"
        out.append(b)
    TAX.write_text("".join(out), encoding="utf-8")


def write_taxonomy_md(tax, titles):
    modes = tax["failure_modes"]
    out = [
        "# Failure-mode taxonomy",
        "",
        "<!-- GENERATED from failure-modes.yaml by scripts/build.py. Do not edit by hand. -->",
        "",
        f"{len(modes)} failure modes used to tag incidents (`failure_modes` in `incidents/*.yaml`) and traces. "
        "The machine-readable source of truth is [`failure-modes.yaml`](failure-modes.yaml). "
        "A mode with no linked incident is a known pattern we have not yet verified against a public source.",
        "",
        "| id | mode | group | linked incidents |",
        "|---|---|---|---|",
    ]
    for m in modes:
        out.append(f"| `{m['id']}` | {m['name']} | {m['group']} | {len(m['example_incidents'])} |")
    out.append("")
    for m in modes:
        out += [
            f"## {m['name']}",
            "",
            f"`{m['id']}` · group: {m['group']}",
            "",
            f"**Definition.** {m['definition']}",
            "",
            f"**Example.** {m['example']}",
            "",
            f"**Detection / eval idea.** {m['detection_eval_idea']}",
            "",
            "**Typical loss types.** " + ", ".join(f"`{t}`" for t in m["typical_loss_types"]),
            "",
            "**Linked incidents.**",
        ]
        if m["example_incidents"]:
            out += [f"- [`{i}`](../incidents/{i}.yaml): {titles[i]}" for i in m["example_incidents"]]
        else:
            out.append("- None catalogued yet.")
        out.append("")
    (ROOT / "taxonomy/failure-modes.md").write_text("\n".join(out), encoding="utf-8")


def count_table(header, counter, order=None):
    rows = [f"| {header} | incidents |", "|---|---|"]
    keys = order or [k for k, _ in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))]
    rows += [f"| `{k}` | {counter[k]} |" for k in keys if counter[k]]
    return rows


def write_index(incidents):
    path = ROOT / "incidents/README.md"
    text = path.read_text(encoding="utf-8")
    by_year = Counter(i["date"][:4] for i in incidents)
    gen = [
        "<!-- GENERATED:START by scripts/build.py. Do not edit between the markers. -->",
        "",
        f"**{len(incidents)} entries.** Flat exports: [`../data/incidents.jsonl`](../data/incidents.jsonl), "
        "[`../data/incidents.csv`](../data/incidents.csv).",
        "",
        "### By year",
        "",
        *count_table("year", by_year, sorted(by_year)),
        "",
        "### By category",
        "",
        *count_table("category", Counter(i["category"] for i in incidents)),
        "",
        "### By system type",
        "",
        *count_table("system_type", Counter(i["system_type"] for i in incidents)),
        "",
        "### By severity",
        "",
        *count_table("severity", Counter(str(i["severity"]) for i in incidents), ["5", "4", "3", "2", "1"]),
        "",
        "## Index",
        "",
        "Newest first.",
        "",
        "| date | incident | category | system type | sev | verification | failure modes |",
        "|---|---|---|---|---|---|---|",
    ]
    for i in sorted(incidents, key=lambda i: (i["date"], i["id"]), reverse=True):
        title = i["title"].replace("|", "\\|")
        modes = ", ".join(f"`{m}`" for m in i["failure_modes"])
        gen.append(
            f"| {i['date']} | [{title}]({i['id']}.yaml) | `{i['category']}` | `{i['system_type']}` "
            f"| {i['severity']} | `{i['verification_status']}` | {modes} |"
        )
    gen += ["", "<!-- GENERATED:END -->"]
    text, n = re.subn(r"(?s)<!-- GENERATED:START.*?<!-- GENERATED:END -->", lambda _: "\n".join(gen), text)
    assert n == 1, "incidents/README.md: GENERATED markers not found"
    path.write_text(text, encoding="utf-8")


def write_exports(incidents):
    d = ROOT / "data"
    d.mkdir(exist_ok=True)
    incidents = sorted(incidents, key=lambda i: i["id"])
    with open(d / "incidents.jsonl", "w", encoding="utf-8") as f:
        for i in incidents:
            f.write(json.dumps(i, ensure_ascii=False, sort_keys=True) + "\n")
    cols = [
        "id", "date", "date_precision", "title", "category", "system_type", "model_or_agent",
        "vendor_or_deployer", "sector", "failure_modes", "severity", "harm_types", "loss_amount",
        "loss_currency", "loss_confidence", "outcome_types", "root_cause_attribution",
        "verification_status", "n_sources", "first_source_url", "summary",
    ]
    with open(d / "incidents.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for i in incidents:
            loss = i.get("loss_estimate") or {}
            w.writerow({
                **{k: i.get(k, "") for k in cols[:9]},
                "failure_modes": ";".join(i["failure_modes"]),
                "severity": i["severity"],
                "harm_types": ";".join(i["harm_types"]),
                "loss_amount": loss.get("amount", ""),
                "loss_currency": loss.get("currency", ""),
                "loss_confidence": loss.get("confidence", ""),
                "outcome_types": ";".join(i["outcome"]["types"]),
                "root_cause_attribution": i["root_cause"]["attribution"],
                "verification_status": i["verification_status"],
                "n_sources": len(i["source_urls"]),
                "first_source_url": i["source_urls"][0]["url"],
                "summary": " ".join(i["summary"].split()),
            })


def main():
    incidents = [load(p) for p in sorted((ROOT / "incidents").glob("*.yaml"))]
    sync_taxonomy(incidents)
    write_taxonomy_md(load(TAX), {i["id"]: i["title"] for i in incidents})
    write_index(incidents)
    write_exports(incidents)
    print(f"built: {len(incidents)} incidents")


if __name__ == "__main__":
    main()
