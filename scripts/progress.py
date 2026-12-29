"""Render the public progress table. Optionally import local Astra states."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter

ICONS = {"pending": "⬜", "active": "🔵", "partial": "🟡", "done": "✅",
         "blocked": "🔴", "na": "➖", "paused": "⏸️"}
STAGES = {"typesetting": "Typesetting", "astra": "Astra (local)",
          "proofreading": "Proofreading on main", "exercises": "Exercise extraction",
          "solutions": "Solutions", "translation": "Chinese translation"}
STATES = {"compiled": "done", "waiting": "pending", "reviewing": "active",
          "compiling": "active", "paused": "paused", "interrupted": "paused",
          "error": "blocked", "build_error": "blocked", "blocked": "blocked"}


def render(rows):
    lines = ["# Volume progress", "",
             f"{len(rows)} volumes · [Edit the CSV](progress.csv) · [Contributor guide](AGENTS.md#update-progress) · [Exercise coverage](Exercise/coverage.csv)", "",
             "⬜ Not started · 🔵 In progress · 🟡 Partial · ✅ Complete · 🔴 Blocked · ⏸️ Paused · ➖ Not applicable", "",
             "## Summary", "",
             "| Stage | Complete / applicable | Complete % | Active | Partial | Pending | Blocked | Paused | N/A |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for key, label in STAGES.items():
        counts = Counter(r[key] for r in rows)
        n = len(rows) - counts["na"]
        pct = f"{100 * counts['done'] / n:.1f}%" if n else "—"
        detail = " | ".join(str(counts[k]) for k in ("active","partial","pending","blocked","paused","na"))
        lines.append(f"| {label} | {counts['done']} / {n} | {pct} | {detail} |")
    lines += ["", "## Volumes", "",
              "**Astra** tracks the local review pass and rebuild. It includes targeted visual sampling. **Proofreading** tracks revisions merged into this repository. A local check mark alone does not mean the public files have changed.",
              "", "**Exercises** starts at partial where local fragments exist. A zero extraction count stays pending until someone checks the original. **Solutions** tracks separate solution work. The presence of printed answers alone does not complete this stage.",
              "", "The owner column shows active Astra work alongside contributor assignments. Check the issue before claiming a task. Blank assignments do not automatically make a volume available.",
              "", "| ID | Title | Typesetting | Astra | Proofreading | Exercises | Solutions | Translation | Assigned to |",
              "| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |"]
    for row in rows:
        book = row["id"]
        owners = [row["assigned_to"]] if row["assigned_to"] else []
        if row["astra"] == "active":
            owners.insert(0, "Astra (review)")
        cells = [f"[{book}](ConvertedLatex%28EN%29/{book}/)", row["title"]]
        cells += [ICONS[row[k]] for k in STAGES]
        cells.append("; ".join(owners) or "—")
        lines.append("| " + " | ".join(c.replace("|", r"\|") for c in cells) + " |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--astra", type=Path, help="Local status.json for maintainers")
    args = parser.parse_args()
    source = Path("progress.csv")
    with source.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if args.astra:
        state = json.loads(args.astra.read_text(encoding="utf-8"))
        for row in rows:
            status = state.get(row["id"], {}).get("status")
            row["astra"] = STATES.get(status, row["astra"])
    markdown = render(rows)
    if args.astra:
        with source.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    Path("PROGRESS.md").write_text(markdown, encoding="utf-8")


if __name__ == "__main__":
    main()
