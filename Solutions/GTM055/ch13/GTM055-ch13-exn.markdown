# Chapter 13 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L100)

**Status:** Solved

The assertion is false for the merely quasinormed target $F$ allowed in the statement. Take $E=G=\ell_2$ and an everywhere-defined discontinuous linear functional $u$ on $\ell_2$, obtained by prescribing $u(e_n)=n$ for $n\geq1$ and extending the coordinate vectors to a Hamel basis. Give the same vector space $F$ the norm $\|x\|_F=\|x\|_2+|u(x)|$. Let both $T:E\to F$ and $S:F\to G$ be the algebraic identity. Then $S$ is injective and contractive, and $ST$ is continuous. But $e_n/n\to0$ in $E$ while $\|T(e_n/n)\|_F\geq1$.

If $F$ is complete, the intended conclusion follows. Whenever $x_n\to x$ and $Tx_n\to y$, continuity gives $Sy=\lim STx_n=STx$. Injectivity yields $y=Tx$, so the graph is closed in the product of the two F-spaces. Apply the closed graph theorem. The missing completeness is essential for this argument.
