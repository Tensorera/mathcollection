# Chapter 13 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L5)

**Status:** Solved

Let $K=\ker T$. Both $E/K$ and the closed range $R$ are Banach spaces. The induced map $U:E/K\to R$ is bijective and bounded, since $\|Tx\|\leq\|T\|\inf_{k\in K}\|x+k\|$. Thus $U^{-1}$ is bounded by the open mapping theorem. For $y\ne0$ choose a representative $x$ of $U^{-1}y$ with $\|x\|\leq2\|U^{-1}y\|$, possible by the quotient norm definition. For $y=0$ take $x=0$. We can therefore take $M=1+2\|U^{-1}\|$. If $T$ is injective, the representative solving $Tx=y$ is unique, so $\|Tx\|\geq\|x\|/M$ for every $x$. This argument only needs closed range, even without surjectivity onto $F$.
