# 12.2.4. Theorem (Jordan-Dickson). (v)

**Label:** 12.2.4. Theorem (Jordan-Dickson). (v)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss02-the-projective-special-linear-groups.tex#L96)

**Status:** Solved

The intended form of the partially garbled matrix display is that $z-I$ has zero columns beyond the second. Write $D=x-I$. By (iv), column $j$ of $D$ is $-a_{1j}ye_2$ whenever $j\ge2$. If all $a_{1j}$ for $j\ge3$ vanish, take $z=x$.

Otherwise choose $k\ge3$ with $a_{1k}\ne0$ and put

$$u=I-\sum_{2\le j\le n,\ j\ne k}\frac{a_{1j}}{a_{1k}}E_{kj}.$$

This product of elementary transvections has determinant one. Right multiplication by $u$ subtracts $a_{1j}/a_{1k}$ times column $k$ from column $j$ for every indicated $j$. Hence $Du$ is supported in columns $1,k$. Let $f$ act on coordinates $2,k$ by the matrix with rows $(0,1),(-1,0)$ and fix the other coordinates. Then $Duf$ is supported in columns $1,2$ and $\det f=1$.

Now $z=(uf)^{-1}x(uf)$ belongs to $H$ and is nonidentity. Left multiplication preserves zero columns, so $z-I=(uf)^{-1}Duf$ has the required form.
