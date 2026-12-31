# GTM036 · 14H

- **Statement:** [ch04-ex02-problems.tex · 14H](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch04-ex02-problems.tex)
- **Status:** Solved

Write $c$ for the right side. The left side is at most every column supremum and hence at most $c$. Each column supremum is finite by compactness, so if $c=-\infty$ we are done. Otherwise for finitely many columns take the continuous affine image of $A$ under their joint payoffs minus $c$ in each coordinate. If this compact convex set misses the closed positive orthant, strong separation gives a nonzero vector $w$ with supremum on the image strictly below its infimum on the orthant. All entries are nonnegative since otherwise that infimum is negative infinity. Normalize their sum to one. The infimum is zero, so the column obtained by mixing with weights $w$ has supremum below $c$ by affinity, impossible. Thus the closed sets of rows attaining at least $c$ in each column have the finite intersection property. Compactness gives a common row, proving equality.
