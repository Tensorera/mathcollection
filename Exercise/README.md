# Exercise archive

English exercise statements are in the chapter sources. The volume directories here are placeholders for the future Markdown archive.

The first extraction produced **76,464 nonempty TeX fragments across 290 volumes**. Another 14 volumes yielded no fragments. Check the current LaTeX chapters before concluding that those books contain no exercises.

## Read the [coverage report](coverage.csv)

The report compares the initial English drafts with the local extraction by chapter filename and exact text.

| Column | Meaning |
| --- | --- |
| `archived` | TeX fragments extracted locally |
| `in_tex` | Complete `exercise` environments contained within a single chapter file |
| `unmatched` | Fragments found only in the local extraction |
| `extra` | Environments found only in the chapter sources |
| `empty` | Empty extracted environments |
| `multi_item` | Fragments with multiple `\\item` commands, possibly subparts of one problem |

## Check problem boundaries

Fragment counts alone cannot establish the number of distinct problems.

- **GTM009** — Problem 5 spans physical pages 43–44 and files `ch03-ex037` and `ch03-ex038`. Keep parts (a) through (d) together.
- **GTM019** — The 253 fragments include 250 numbered problems and three examples. Reviewers matched each numbered problem to its hint and solution.
- **GTM146** — The versions of `ch06-s031` differ. Check the current LaTeX file before archiving.

Follow the [contributor guide](../AGENTS.md) for assignments and file paths. Join fragments by LaTeX problem number, separate examples from exercises, and never supply missing answers.
