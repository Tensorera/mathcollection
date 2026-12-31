# 2.5.7. Examples. (III). Conjugacy in S(M)

**Label:** 2.5.7. Examples. (III). Conjugacy in S(M)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss05-classes-of-conjugate-elements.tex#L88)

**Status:** Solved

Use the source's right-action convention, writing $u(ab)=(ua)b$. The equation $a'=x^{-1}ax$ is equivalent to $(ua)x=(ux)a'$ for every $u\in M$. Hence $x$ sends each orbit under $a$ bijectively to an orbit under $a'$, preserving its length and matching fixed points with fixed points. This proves necessity.

Conversely, match the cycles of each cardinality bijectively. For each matched pair choose base points $u,v$ and prescribe $(ua^k)x=v(a')^k$ for every $k\in\mathbf Z$. For a finite cycle of length $d$, the repetitions on each side occur exactly modulo $d$. For an infinite cycle all the indexed points are distinct on both sides. Thus each prescription gives a bijection, and together they define a permutation of $M$. The formula implies $(wa)x=(wx)a'$ for every $w$, proving the claimed conjugacy and justifying the displayed relabeling.

Infinite cycles here must be understood as doubly infinite orbits indexed by $\mathbf Z$. A one-sided infinite shift would omit a preimage of its first point. For the finite example on line 94, matching the cycles in order sends $(1,2,3,4,5,6)$ to $(1,5,2,4,3,6)$ respectively. The other permutation has cycle lengths $2,3,1$ instead of $2,4$, excluding conjugacy.
