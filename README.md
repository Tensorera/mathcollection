# mathcollection

**[View progress by volume and stage](PROGRESS.md)** · [Update an assignment](AGENTS.md#update-progress)

A collaborative LaTeX edition of *Graduate Texts in Mathematics* (GTM). The collection contains 304 English drafts across 303 series numbers. GTM095 spans two volumes, `GTM095-1` and `GTM095-2`.

The drafts may contain OCR and typesetting errors. Astra reviews the books locally. Maintainers merge those revisions one volume at a time.

| Directory | Contents |
| --- | --- |
| [ConvertedLatex(EN)](ConvertedLatex%28EN%29/) | English sources, title-only opening pages, chapters, figures, and source-page mappings |
| [ConvertedLatex(CN)](ConvertedLatex%28CN%29/) | Reserved for Chinese translations. Work has yet to begin. |
| [Exercise](Exercise/) | Extraction statistics by volume. The standalone Markdown archive is pending. |

## Build a volume

Install Bash, XeLaTeX, Latin Modern Roman, and Latin Modern Math. A full TeX Live installation is recommended. Make sure fontconfig can find both fonts. Run this command from the repository root.

```bash
bash build.sh GTM001
```

The script runs XeLaTeX twice with shell escape disabled. Open `ConvertedLatex(EN)/GTM001/build/main.pdf` and inspect the rendered pages alongside `build/pass-2.log` in the same volume directory. Output page numbers can change between builds.

Titles were cleaned up from the source catalog and still need verification. Original PDFs, scanned opening pages, build outputs, and work logs stay local.

## Contribute

Read [AGENTS.md](AGENTS.md), then claim an available task in [Issues](https://github.com/Tensorera/mathcollection/issues). Work on a separate branch and submit a pull request. Use English for repository documentation, issues, and pull requests.

This repository is public. Keep source PDFs, private information, and credentials out of branches, issues, and pull requests. Rights to the original works remain with their respective holders.

## Initial build results

All 304 volumes compiled locally in two passes. Every first page contained text and no images. **36 volumes reported overfull boxes** on the second pass and need visual inspection.

The [build audit](build-audit.csv) records the output page count (`pages`), text extracted from the first page (`title`), and second-pass warning counts (`missing_chars`, `undefined_refs`, `overfull`). These automated checks leave page-by-page visual review outstanding. Report fresh results for changed volumes in each pull request.

See the [exercise extraction report](Exercise/README.md) for how fragments relate to individual problems.
