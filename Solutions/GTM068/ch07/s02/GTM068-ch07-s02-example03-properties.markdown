# Section 7.2, Example 3, spectral family properties

**Label:** Section 7.2, Example 3, spectral family properties

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L98) · [Spectral family axioms](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L4) · [Formula (7.14)](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L92)

For any index subset $J$, orthogonality gives $\sum_{j\in J}\|P_jf\|^2\le\|f\|^2$, so the sum of the projected vectors converges in norm. The resulting operator is the orthogonal projection onto the closed sum of the corresponding ranges, because it fixes that sum and annihilates its orthogonal complement. This proves (a) for the indicated threshold sets. Nested thresholds give nested projection ranges and $E(s)E(t)=E(s)$ for $s\le t$, proving (b). Since the ranges together span $H$, $\sum_j\|P_jf\|^2=\|f\|^2$. Dominated convergence of this summable family gives $\|E(t)f\|\to0$ as $t\to-\infty$ and $\|(I-E(t))f\|\to0$ as $t\to+\infty$, proving (d).

The strict threshold $\lambda_j<t$ printed in (7.14) fails right continuity whenever $P_j\ne0$. For a nonzero $f\in R(P_j)$, $E(\lambda_j)f=0$ but $E(\lambda_j+\epsilon)f=f$ for every $\epsilon>0$. For the right-continuous convention of (7.11) replace the threshold by $\lambda_j\le t$. Then $\|(E(t+\epsilon)-E(t))f\|^2=\sum_{t<\lambda_j\le t+\epsilon}\|P_jf\|^2\to0$ by dominated convergence. The strict version instead gives the left-continuous convention mentioned in the remark.
