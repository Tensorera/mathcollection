# 11.3.1 (minimal idempotents)

**Label:** 11.3.1 (minimal idempotents)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L12-L34)

Call a class active if some member of the algebra has a nonzero coefficient there. An idempotent $u$ satisfies $\widehat u(n)^2=\widehat u(n)$, so its transform takes values in $\{0,1\}$. By Riemann–Lebesgue its support is finite. This support is a union of active classes, and 11.3.2 places each corresponding $e_S$ in the algebra. Fourier uniqueness gives $u=\sum_S e_S$ over these classes. Conversely every such finite sum is idempotent because the supports are disjoint. In any decomposition into nonzero idempotents the supports must be disjoint, since otherwise some coefficient of the sum exceeds one. A single class cannot be partitioned into smaller nonempty unions of classes, proving the minimality assertion for nonzero idempotents.

There is a qualification to the earlier assertion about arbitrary $r$ at line 14. All infinite classes force zero coefficients by Riemann–Lebesgue, so two distinct infinite classes would merge in the induced relation. For $r$ with at most one infinite class, the polynomials $e_S$ for finite classes separate all distinct classes, giving the asserted equality of relations.
