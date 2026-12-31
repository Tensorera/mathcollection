# Theorem 31.15 — Extracting a measure from product compactness

**Label:** Theorem 31.15. — (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L355)

**Status:** Solved

Assume (vi). Take one coordinate for every function $f:m\to p$ with $0<p<m$, using its nonempty range as a discrete space. Every factor has size $<m$ and is $(m,\infty)$-compact. In their product let $t_\alpha(f)=f(\alpha)$ for $\alpha<m$. The characteristic functions of singletons isolate the $t_\alpha$ in $D=\{t_\alpha:\alpha<m\}$. If $D$ were closed, its complement and these isolating open sets would give a cover with no subcover of size $<m$. Choose $u\in\overline D\setminus D$.

For $X\subseteq m$ put $\mu(X)=u(1_X)$. Every finite collection of coordinate values of $u$ is realized by some $t_\alpha$. Consequently complementary indicators have opposite values, intersections satisfy the ordinary binary truth table, and the constant-one and constant-zero indicators have their prescribed values. If a singleton had value one, agreement on that indicator and any other coordinate would force $u=t_\alpha$, impossible.

For a partition into $p<m$ nonempty cells use its cell-index function $f:m\to p$. Let $j=u(f)$. Agreement on $f$ and the indicator of cell $j$ forces that cell to have value one. Every other cell has value zero. Apply this to any disjoint family of size $<m$ together with the complement of its union if nonempty. Its union has value one exactly when one of the original cells does. This proves 31.13 and hence measurability.
