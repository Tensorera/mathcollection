# II§12 Theorem 12.7, three-generator verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s12-mal-cev-conditions.tex#L350-L354) · [Mal'cev theorem](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s12-mal-cev-conditions.tex#L80) · [Jónsson theorem](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s12-mal-cev-conditions.tex#L272-L308)

**Label:** II§12 Theorem 12.7, three-generator verification

**Status:** Solved

Write $F=F_V(\bar x,\bar y,\bar z)$ and $\alpha=\Theta(\bar x,\bar y)$, $\beta=\Theta(\bar y,\bar z)$, $\gamma=\Theta(\bar x,\bar z)$. The congruence $\alpha$ is the kernel of the substitution identifying $y$ with $x$ and fixing $x,z$. Indeed it contains the generating pair, and every term is $\alpha$-equivalent to its substituted term by compatibility. The same applies to $\beta,\gamma$. Equalities between free term values are exactly identities in $V$.

If $F$ has permutable congruences, the path $\bar x\mathrel{\alpha}\bar y\mathrel{\beta}\bar z$ gives an element $p$ with $\bar x\mathrel{\beta}p\mathrel{\alpha}\bar z$. Represent it by a ternary term. Substitution gives $p(x,y,y)\approx x$ and $p(x,x,z)\approx z$ in $V$. Theorem 12.2 makes $V$ congruence-permutable.

If $\operatorname{Con}F$ is distributive, then $(\bar x,\bar z)\in\gamma\wedge(\alpha\vee\beta)=(\gamma\wedge\alpha)\vee(\gamma\wedge\beta)$. Choose a finite path from $\bar x$ to $\bar z$ alternating these two edge relations, beginning with $\gamma\wedge\alpha$, inserting stationary edges if necessary. Represent the vertices by terms $p_0=x,\ldots,p_n=z$. Every vertex is $\gamma$-related to $\bar x$, giving $p_i(x,y,x)\approx x$. Even edges yield $p_i(x,x,z)\approx p_{i+1}(x,x,z)$ and odd edges yield $p_i(x,y,y)\approx p_{i+1}(x,y,y)$. These are the Jónsson identities of Theorem 12.6, so $V$ is congruence-distributive.

Conversely either property of $V$ holds for its free algebra because $F\in V$. The trivial variety satisfies both properties directly.
