# Proposition 6.

**Label:** Proposition 6.

[Source](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch03-s06-groups-of-automorphisms.tex#L83) · [Deferred proof](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch03-s06-groups-of-automorphisms.tex#L89) · [Theorem 5](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch03-s05-semi-linear-isomorphisms.tex#L94)

**Status:** Solved

**Source defect.** Part (ii) on line 87 begins “If $\mathcal A(V)$ is the split product” and has no consequent. The geometry itself is not the group under discussion. The statement consistent with the group notation on line 12 and the specified linear subgroup is that $\operatorname{Af}\mathcal A(V)$ is the split product of $(L,T)$. We prove this reading alongside (i).

For (i) let $S$ be the maps induced by semilinear automorphisms and $T$ the translations. The maps $f\mapsto\mathcal A(f)$ and $v\mapsto\mathcal A(t_v)$ preserve multiplication, the latter because $t_vt_w=t_{v+w}$. Both are injective since the action on singleton points recovers the point map, and both are onto the respective subgroups by definition. Thus $S\cong S(V)$ and $T\cong(V,+)$.

By Theorem 5 in dimension at least two every automorphism has point map $x\mapsto xf+v$. Evaluating at zero determines $v$, then subtraction determines $f$, so the factorization is unique. In the right-action convention the product of $(f,v)$ and $(g,w)$ is $(fg,vg+w)$ by additivity of $g$. Consequently projection to $f$ is a surjective homomorphism with kernel exactly $T$. This verifies both split-product conditions.

For (ii) affinities are exactly the same point maps with $f$ linear. Restricting the preceding product, factorization and projection to linear parts proves the split product with $L\cong\operatorname{Aut}V$ and the same $T$.
