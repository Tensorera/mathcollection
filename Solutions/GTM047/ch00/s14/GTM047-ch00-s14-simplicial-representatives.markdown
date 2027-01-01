# Section 14 — simplicial representatives (1)

**Label:** Section 14 — simplicial representatives (1)

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Assertion (1)](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L126)

**Status:** Solved

Let $p:[0,1]\to|K|$ be a loop based at the vertex $P_0$. Its compact image meets only finitely many simplexes by K.3 and a finite neighborhood subcover. Their faces form a finite subcomplex containing the image. Work in this finite complex.

The inverse images of open vertex stars cover $[0,1]$. Choose a sufficiently fine subdivision so that the closed star of each domain vertex lies in one such inverse image, by the Lebesgue number lemma. At the two endpoints prescribe the target vertex $P_0$, which is possible by continuity and openness of its star. For every other subdivision vertex select a target vertex whose open star contains the image of its closed star. The selected vertices at adjacent domain vertices span a simplex or coincide, since both open stars contain the image of any interior point of their common edge. Extend the assignments affinely on each edge. This gives a simplicial path $q$ in $|K^1|$ based at $P_0$.

At each parameter $t$ the selected vertices on its smallest domain face all belong to the carrier simplex of $p(t)$, by the open-star condition. Thus $q(t)$ and $p(t)$ lie in a common simplex. Straight interpolation between them is a continuous homotopy in $|K|$, fixed at the two endpoints. This proves the claimed representative exists.
