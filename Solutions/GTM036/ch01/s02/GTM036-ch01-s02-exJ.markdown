# GTM036 · 2J

- **Statement:** [ch01-ex02-problems.tex · 2J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch01-ex02-problems.tex)
- **Status:** Solved

Choose the indicated witnesses. The $r$ augmented vectors $(x_i,1)$ in dimension $n+1$ are dependent. In a nontrivial relation both signs occur by the last coordinate. Moving negative terms across and dividing by the positive coefficient sum yields equal convex combinations with disjoint supports. For each set at least one support avoids its index, so their common value lies in it.

Induct on finite family size starting at $n+1$, using the first assertion on all one-member deletions. Smaller selections extend to that size when enough members exist. Fix one compact member and intersect it with all others, closed by Euclidean compactness. The finite intersection property gives the conclusion. If distinct members are required and fewer than $n+1$ exist, the hypothesis is vacuous and the conclusion can fail (a singleton family containing the empty set for $n\ge1$). Allowing repetitions handles small nonempty families directly.
