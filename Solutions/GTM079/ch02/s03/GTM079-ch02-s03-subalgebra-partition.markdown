# §2.3 — partition associated with a sub-sigma-algebra

**Label:** §2.3 — partition associated with a sub-sigma-algebra

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L70-L74)

Let $\mathcal F\subseteq\mathcal B$ on a Lebesgue probability space. Its measure algebra is separable for the metric $d([A],[B])=m(A\triangle B)$, since the ambient measure algebra is separable and metrizable. Choose a countable dense family of representatives $F_j\in\mathcal F$. Every $F\in\mathcal F$ equals a member of $\mathcal G=\sigma(F_j:j\ge1)$ modulo zero. Indeed choose $F_{j_k}$ with $m(F\triangle F_{j_k})<2^{-k}$. Borel–Cantelli implies that the indicators agree eventually almost everywhere, so $\liminf_kF_{j_k}$ is a suitable representative.

Define $q(x)=(\chi_{F_j}(x))_{j\ge1}$ into Cantor space. Its nonempty fibers form a partition $\zeta$ into measurable sets. Every $\mathcal G$-set is saturated for this partition. Conversely, let $A$ be measurable and saturated. On a conull standard Borel model choose Borel subsets $A_0\subseteq A$ and $B_0\subseteq A^c$ whose union is conull, and restrict to a conull Borel domain where $q$ is Borel. Such a domain exists by replacing its countably many measurable coordinates with Borel versions. The images $q(A_0)$ and $q(B_0)$ are disjoint analytic sets because $A$ is saturated. The analytic separation theorem gives a Borel set $C$ containing the first image and disjoint from the second. Then $A=q^{-1}C$ modulo zero. Consequently the saturated measurable sets represent exactly $\widetilde{\mathcal F}$.

For $\mathcal F=\mathcal B$ on the standard model the singleton partition works. On a general Lebesgue space defined only up to isomorphism, one can retain an exceptional measurable null cell outside the standard model. This changes no measure-algebra class.
