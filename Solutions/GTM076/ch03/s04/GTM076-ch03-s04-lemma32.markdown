# Lemma 3.2

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch03-s04-construction-of-projective-schemes.tex#L26)

**Label:** Lemma 3.2

**Status:** Solved

Write $d=\deg\alpha>0$, $e=\deg\beta>0$ and $t=\beta^d/\alpha^e$. Inverting both $\alpha$ and $\beta$ in $A$ is equivalent to inverting $\alpha$ and then $t$, since $\beta^d=t\alpha^e$. Hence $A_{\alpha\beta}\cong(A_\alpha)_t$ as graded rings, and $t$ has degree zero. Taking degree-zero parts commutes with localization at a degree-zero element, because the homogeneous components of a numerator can be taken separately with the same denominator. Consequently $A_{[\alpha\beta]}\cong(A_{[\alpha]})_t=A_{[\alpha]}[\alpha^e/\beta^d]$. This is an $A_0$-isomorphism and remains valid when a localization is the zero ring.

For a homogeneous prime $P$ avoiding $\alpha$, its corresponding prime in $A_{[\alpha]}$ avoids $t$ precisely when $\beta\notin P$. On that open, extending the degree-zero prime by localization gives the degree-zero part of $PA_{\alpha\beta}$, because the localization is by $t$ of degree zero. Thus the two routes in the displayed diagram send every point to the same prime. This is the asserted restriction compatibility.
