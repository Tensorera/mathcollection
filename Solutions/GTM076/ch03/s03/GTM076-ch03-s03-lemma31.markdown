# Lemma 3.1, proof (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch03-s03-finitely-generated-graded-rings.tex#L56)

**Label:** Lemma 3.1, proof (3)

**Status:** Solved

Let $d=\deg\alpha>0$ and $P'$ be a prime of the degree-zero ring $A_{[\alpha]}$. First justify that $I_m=\{b\in A_m:b^d/\alpha^m\in P'\}$ gives a homogeneous ideal. In $A_\alpha$ take the radical $J=\sqrt{P'A_\alpha}$. Its contraction to the degree-zero part is $P'$, because the degree-zero component of the extended homogeneous ideal is exactly $P'$, which is radical. For homogeneous $b\in A_m$, membership of $b/1$ in $J$ is equivalent to membership of $b^d/\alpha^m$ in $P'$. Thus $I_m$ is the degree-$m$ part of the contraction of $J$, and the direct sum $I$ of these parts is an ideal.

For homogeneous $b,c$, membership of $bc$ in $I$ forces one factor into $I$ by applying primality of $P'$ to $(b^d/\alpha^{\deg b})(c^d/\alpha^{\deg c})$. To handle arbitrary elements, work in the graded quotient $A/I$. For nonzero elements choose their respective highest nonzero homogeneous parts. The product of these parts is nonzero by the homogeneous argument and is the highest part of the product. Thus $A/I$ has no zero divisors. Also $\alpha\notin I$ since $\alpha^d/\alpha^d=1$. Finally $b/\alpha^j$ of degree zero belongs to the prime corresponding to $I$ exactly when $(b/\alpha^j)^d\in P'$, equivalently when $b/\alpha^j\in P'$. This proves the required surjectivity.
