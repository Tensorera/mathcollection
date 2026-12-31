# Chapter 14 · Example E.

**Label:** Example E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L435-L491)

**Status:** Solved

Let $S$ be the left shift on bounded sequences and let $\mathcal P$ consist of all finite equal-weight averages of nonnegative powers of $S$, repetitions allowed. These contractions commute, contain the identity and are closed under products by expanding the double sum. Define $\sigma(x)=\inf_{A\in\mathcal P}\|Ax\|_\infty$. Nonnegativity and absolute homogeneity follow immediately. For $A,B\in\mathcal P$ we have

$$\sigma(x+y)\leq\|AB(x+y)\|_\infty\leq\|Ax\|_\infty+\|By\|_\infty.$$

Taking separate infima proves subadditivity. Also $\sigma(x)\leq\|x\|_\infty$.

If $x$ converges to $a$, every $Ax$ has limit $a$, hence $\sigma(x)\geq|a|$. Conversely $\|S^m x\|_\infty\to|a|$, proving equality. Thus the ordinary limit functional on $c$ has pseudonorm bound one, attained on the constant sequence one. Proposition 14.4 extends it to $\varphi$ with the same bound. The average of $S^j(x-Sx)$ for $0\leq j<M$ is $(x-S^Mx)/M$, of norm at most $2\|x\|_\infty/M$. Hence $\sigma(x-Sx)=0$ and $\varphi(x)=\varphi(Sx)$. Iteration gives invariance under every tail shift. Finally $|\varphi(x)|\leq\sigma(x)\leq\|x\|_\infty$, and the constant sequence one proves that the ordinary operator norm is one as well.
