# GTM027 · Chapter 2 · H

- **Statement:** [ch02-ex01-problems.tex, H](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

Common cuts give common refinements. Ignore zero-length pieces in sums.

(a) Cutting preserves total length while decreasing each upper bound and increasing each lower bound weakly. Both sums are bounded in magnitude by $M(b-a)$ for $|f|\le M$, hence converge by 2.F.

(b) Multiply the pointwise bounds by lengths and add.

(c) On every subdivision choose tags within $e/(1+b-a)$ in value of each supremum, or analogously each infimum. Total error is below $e$, giving cofinality.

(d) Equal limits squeeze every tagged sum. Conversely if tagged sums converge to $L$, beyond a fixed subdivision all tags give error below $e$. By (c) both extreme sums then have error at most $2e$, for arbitrary $e>0$.

(e) The identity on pairs eventually meets each mesh threshold since refinement never increases mesh.

(f) Mesh convergence therefore implies refinement convergence with the same limit. Conversely fix a subdivision with extreme sums within $\epsilon/2$ of the common limit. Insert its $k$ interior cuts into any mesh-$h$ subdivision. Only intervals of total length at most $kh$ are split. Retain tags on unchanged pieces and tag new pieces arbitrarily. The refined sum lies between the fixed extremes and the change is bounded by $2Mkh$, below $\epsilon/2$ for sufficiently small mesh, attainable by equal divisions.
