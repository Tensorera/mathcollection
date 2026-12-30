# GTM039 · 1.5.B

- **Statement:** [ch01-s05-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s05-ex01-exercises.tex)
- **Status:** Solved

We call the zero algebra both GCR and NGCR.

**Existence.** Define ideals $J_\alpha$ of $A$ by transfinite induction. $J_0=0$. If $J_\alpha$ is defined and $\mathop{\mathrm{CCR}}(A/J_\alpha)\ne0$, let $J_{\alpha+1}$ be the inverse image of $\mathop{\mathrm{CCR}}(A/J_\alpha)$ in $A$. If $\mathop{\mathrm{CCR}}(A/J_\alpha)=0$, stop. For a limit ordinal $\beta$ let $J_\beta$ be the closure of $\bigcup_{\alpha\lt \beta}J_\alpha$. Since the ideals increase strictly, the process stops, at some $\alpha_0$, because the cardinality of $A$ bounds the number of steps. Let $K=J_{\alpha_0}$. Then $A/K$ has no nonzero CCR ideal, so it is NGCR. $\lbrace J_\alpha:\alpha\le\alpha_0\rbrace$ is a composition series of $K$ with CCR quotients, so $K$ is GCR by Theorem 1.5.5.

**Uniqueness.** Let $K$ and $K'$ both have the properties. The image of $K'$ in $A/K$ is the ideal $L=(K'+K)/K\cong K'/(K'\cap K)$ (Exercise 1.3.A). By Exercise 1.5.A it is a GCR algebra. If $L\neq0$, then $\mathop{\mathrm{CCR}}(L)\ne0$. This is an ideal of $L$, and an ideal of an ideal $L$ of a $C^\ast$-algebra $C$ is an ideal of $C$: for $x\in\mathop{\mathrm{CCR}}(L)$, $y\in C$, Proposition 1.3.1 gives $e_n\in \mathop{\mathrm{CCR}}(L)$ with $x=\lim xe_n$, and also $x=\lim e_nx$ (by adjoints, for $x^\ast$). Then $yx=\lim(ye_n)x$ with $ye_n\in L$, so $yx\in\mathop{\mathrm{CCR}}(L)$, and similarly $xy$. So $A/K$ has a nonzero CCR ideal, a contradiction. Hence $L=0$, that is, $K'\subseteq K$. By symmetry $K\subseteq K'$. $\blacksquare$
