# mathcollection

**[Start here for Dot and cloud workers](HANDOFF.md)**

The English LaTeX in this repository is the source of truth. Use the chapter files and their referenced figures directly. No external books or local services are required.

**[View progress by volume and stage](PROGRESS.md)** · [Update an assignment](AGENTS.md#update-progress)

A collaborative LaTeX edition of *Graduate Texts in Mathematics* (GTM). The collection contains 304 English drafts across 303 series numbers. GTM095 spans two volumes, `GTM095-1` and `GTM095-2`.

The drafts may contain OCR and typesetting errors. The first round of sampled proofreading has been integrated. See the [review audit](review-audit.csv) for coverage and unresolved readings.

| Directory | Contents |
| --- | --- |
| [ConvertedLatex(EN)](ConvertedLatex%28EN%29/) | English sources, title-only opening pages, chapters, figures, and source-page mappings |
| [ConvertedLatex(CN)](ConvertedLatex%28CN%29/) | Reserved for Chinese translations. Work has yet to begin. |
| [Exercise](Exercise/) | Extraction statistics by volume. The standalone Markdown archive is pending. |
| [Solutions](Solutions/) | Worked solutions, partial answers, and author notes by volume. |

## Find a section

Open a volume’s `chapters/` directory. Filenames follow the book’s headings, down to the smallest titled unit identified in the text. For example, [GTM008, Boolean σ-Algebras](ConvertedLatex%28EN%29/GTM008/chapters/ch03-boolean-sigma-algebras.tex) contains definitions and proofs together. [GTM250, Calderón Reproducing Formula](ConvertedLatex%28EN%29/GTM250/chapters/ch01-s01-ss02-calderon-reproducing-formula.tex) sits under section 1.1.

Use `main.tex` or `chapters/tableofcontents.json` for reading order. File prefixes distinguish chapters (`ch`), sections (`s`), subsections (`ss`), deeper headings (`sss`), exercises (`ex`), front matter, and back matter. The numeric parts also serve as ordering keys for unnumbered headings. Check the LaTeX heading before citing a number.

The [section audit](section-audit.csv) counts files matched to contents or bookmarks, headings found in the typeset body alone, and opening fragments without a separate heading. A match is an automated text comparison. OCR, repeated headings and unnumbered sections still need manual review. See [how to trace a section](AGENTS.md#trace-a-section) before integrating edits from older branches.

## Build a volume

Install Bash, XeLaTeX, Latin Modern Roman, and Latin Modern Math. A full TeX Live installation is recommended. Make sure fontconfig can find both fonts. Run this command from the repository root.

```bash
bash build.sh GTM001
```

The script runs XeLaTeX twice with shell escape disabled. Open `ConvertedLatex(EN)/GTM001/build/main.pdf` and inspect the rendered pages alongside `build/pass-2.log` in the same volume directory. Output page numbers can change between builds.

Titles were cleaned up from the source catalog and still need verification. Original PDFs, scanned opening pages, build outputs, and work logs stay local.

## Contribute

Read [AGENTS.md](AGENTS.md), then check [Issues](https://github.com/Tensorera/mathcollection/issues) for overlapping assignments. Work on a separate branch and submit a pull request. Use English for repository documentation, issues, and pull requests.

This repository is public. Keep source PDFs, private information, and credentials out of branches, issues, and pull requests. Rights to the original works remain with their respective holders.

## Diagram inventory

The [diagram audit](diagram-audit.csv) records the initial review queue, retained images and current TikZ-CD environments. The review covered 255 volumes. A count of environments cannot establish how many distinct diagrams a book contains. Check the surrounding LaTeX before changing a diagram.

## Sampled review and build results

The local review covered 9,419 of 116,944 original pages visually and ran automated checks across every volume. It recorded 10,373 fixes, 229 open questions, and 307 suspected errors in the printed books. These are review records, not counts of independently verified changes. The public version retains title-only opening pages, uses typeset contents in place of full-page scans, and preserves existing contributor corrections. GTM070 includes a graphics asset containing diagrams required by the source.

All 304 volumes compiled locally in two passes. Every first page contained text and no images. **10 volumes reported overfull boxes** on the second pass and need visual inspection.

The [build audit](build-audit.csv) records the output page count (`pages`), text extracted from the first page (`title`), and second-pass warning counts (`missing_chars`, `undefined_refs`, `overfull`). These automated checks leave page-by-page visual review outstanding. Report fresh results for changed volumes in each pull request.

See the [exercise extraction report](Exercise/README.md) for how fragments relate to individual problems.
