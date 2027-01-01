# Definition 7.3 — Pullback of open covers

**Label:** Definition 7.3 — Pullback of open covers

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s01-definition-using-open-covers.tex#L20-L28)

Continuity makes every $T^{-1}A$ open. Since $\bigcup_{A\in\alpha}T^{-1}A=T^{-1}X=X$, these sets cover $X$ even if $T$ is not onto. The identity $T^{-1}(A\cap B)=T^{-1}A\cap T^{-1}B$ gives $T^{-1}(\alpha\vee\beta)=T^{-1}\alpha\vee T^{-1}\beta$ as families.

If $\alpha<\beta$, for each $B\in\beta$ choose $A\in\alpha$ containing it. Then $T^{-1}B\subset T^{-1}A$, proving $T^{-1}\alpha<T^{-1}\beta$. Iteration and finite intersections extend both properties to finite time joins. In particular a member of $\bigvee_{i=0}^{n-1}T^{-i}\alpha$ consists of all $x$ with $T^ix\in A_i$ for the chosen members $A_i\in\alpha$ at every time $0\le i<n$.
