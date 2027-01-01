# Cloud handoff for Dot

Use this checkout alone. **The English LaTeX in `ConvertedLatex(EN)/` is authoritative.** All links, exercise labels, hypotheses and answers should refer to the files in the current branch. No PDF, OCR output, external answer key, local service or credentials are needed.

## Current assignments

The cloud continuations of [GTM033](Solutions/GTM033/README.md) and [GTM040](Solutions/GTM040/README.md) have been merged. Their old checkpoints are obsolete.

Local Codex workers are revisiting the 221 individual primary answers marked Partial at commit e561c53a28. Leave those files to the local workers. For new cloud assignments, select unclaimed work using the current progress table and open pull requests. The English LaTeX is authoritative.

## Task for a cloud worker

1. Read [AGENTS.md](AGENTS.md) and [progress.csv](progress.csv). Start with the assigned volume. If you can pick one, choose an unclaimed volume with pending solutions. Check open PRs for overlapping work.
2. Run `python3 scripts/locate_exercises.py GTM033` with the chosen ID. This uses Python's standard library. It lists candidate lines in reading order and links from existing primary answers. Look for exercises in prose too. Confirm actual numbers, boundaries and missing parts in the TeX.
3. Continue the existing solution sequence in English. Save one file per problem with all its subparts. Link to the source and write an original argument. When a statement is incomplete or false, describe the issue precisely and record what you can prove. Keep the statement intact. Do not silently change a hypothesis.
4. Update the volume index and [solution totals](Solutions/README.md). Mark the stage `partial` if work remains. Regenerate [PROGRESS.md](PROGRESS.md) from the CSV. Include the last completed label, next exercise, open issues and checks in the PR. If interrupted, leave a short checkpoint in the volume README.
5. For later volumes, use current assignments and `solutions` status. Count only primary files in `Solutions/`. [SolutionVariants](SolutionVariants/) preserves overlapping contributions for comparison. Do not duplicate them in the totals.

The existing English drafts have had a sampled review. The review and build CSVs are historical measurements. The current TeX determines what the project asks you to solve. Do not launch local queues or seek a different edition.
