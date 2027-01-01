# §5. Associative law for cap products

**Label:** §5. Associative law for cap products

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch08-s05-ex01-exercises.tex#L96-L104)

The displayed law is **false** with the definitions in §3. There $u\otimes v$ is the ordinary tensor of homomorphisms on bidegree $(p,q)$, whereas slant evaluation on $a\otimes b$ carries the sign $(-1)^{|u||a|}$.

Take integral coefficients, $A=B=C=\varnothing$ and $X=S^1\times S^1$. All four couples are excisive since each sum of subcomplexes and the chains of its union are zero. Let $u,v$ be the pullbacks of the positive degree-one generators from the first and second circles respectively, and take $w$ to be the cross product of their fundamental classes. Then $u\cup v$ is the external product of the two generators by naturality and the diagonal definition. Hence
$$
\langle u\cup v,w\rangle=1
$$
by ordinary tensor evaluation and $\xi\zeta\simeq 1$.

To compare the two outputs, put $D=\xi d_\#$ and let $\epsilon$ be augmentation. On a tensor $a\otimes b\otimes c$ of degrees $i,p,q$, contracting by $v$ and then $u$ on $(D\otimes1)D$ contributes $(-1)^{q(i+p)+pi}$, while contracting by the cup on $(1\otimes D)D$ contributes $(-1)^{(p+q)i}$. The two iterated diagonals are chain homotopic by the Eilenberg–Zilber associativity used in §5. Here $i=0$ and $p=q=1$, so after augmentation the common functional apart from sign is the cocycle $\epsilon\otimes u\otimes v$ (using cocycle representatives). Its value on the two diagonals of a cycle is therefore the same. Since $(\epsilon\otimes1)D$ induces the identity by the unit property, we obtain
$$
\epsilon_*((u\cup v)\cap w)=1,\qquad
\epsilon_*(u\cap(v\cap w))=-1.
$$
This disproves the universal assertion without any comparison of triple relative chain models. A graded tensor evaluation for cup would insert the missing $(-1)^{pq}$ in this computation.
