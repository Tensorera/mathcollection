# GTM064 · Chapter 3 · 3.1 (counterexample to increasing continuous approximation)

- **Label:** 3.1 (counterexample to increasing continuous approximation)
- **Statement:** [§3.1, line 76](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch03-s01-definition-and-first-properties-of-convolution.tex#L76)
- **Status:** Solved

**Source defect.** The indicated complement of a closed nowhere dense set gives the wrong indicator. On the circle, $\mathbf1_{T\setminus K}$ is the increasing limit of the continuous nonnegative functions $\min(1,j\,d(x,K))$, where $d$ is circle distance. Viewing the original closed set through the quotient may affect endpoint values only, immaterial for almost everywhere equality.

Instead take $h=\mathbf1_K$ for a closed nowhere dense set of positive measure, for instance a positive-measure Cantor set placed inside a period. If continuous nonnegative $h_j$ increased to $h$ almost everywhere, then each $h_j$ would vanish almost everywhere on the open set $T\setminus K$. Continuity forces it to vanish throughout that open set, since every nonempty open arc has positive measure. Density of the complement then forces $h_j\equiv0$. Their limit cannot equal one on a set of positive measure. This proves the intended assertion with the corrected example.
