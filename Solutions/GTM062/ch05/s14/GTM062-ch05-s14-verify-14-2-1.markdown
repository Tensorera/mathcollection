# 14.2.1. Theorem.

**Label:** 14.2.1. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss02-a-matrix-representation.tex#L14)

**Status:** Solved

Write $a=I+nE_{12}$ and $b=I+nE_{21}$. Since each matrix unit squares to zero, $a^k=I+knE_{12}$ and $b^k=I+knE_{21}$ for all integers $k$. In particular nonzero powers are nonidentity.

For an alternating product starting with $a^{\alpha_1}$, the first row initially becomes $(1,n\alpha_1)$. Thus the quantities in the [initial verification](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss02-a-matrix-representation.tex#L34) satisfy $|x_1|=1<|x_2|=n|\alpha_1|$. Right multiplication by $b^k$ changes $(s,t)$ to $(s+nkt,t)$, and right multiplication by $a^k$ changes it to $(s,t+nks)$. Consequently each new coordinate is $x_{i+2}=x_i+n\alpha_{i+1}x_{i+1}$.

If $|x_i|<|x_{i+1}|$, then $|x_{i+2}|\ge2|x_{i+1}|-|x_i|>|x_{i+1}|$. Hence the final row has a coordinate of absolute value at least two, excluding the identity matrix. For a product starting with $b$, conjugation by the coordinate interchange matrix interchanges $a,b$ and reduces to the same proof. Every nonempty reduced word groups into such alternating nonzero powers, proving freeness.
