# Inclusion (7.4)

**Label:** Inclusion (7.4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s07-the-relation-between-the-fundamental-group-and-the-first-homology-group.tex#L239-L280)

Let $T$ be a singular square with all vertices at the basepoint. Its four oriented edge paths are based loops. Traversing the bottom, right, reversed top and reversed left edges gives the loop $(A_2T)(B_1T)(B_2T)^{-1}(A_1T)^{-1}$. It extends across the square via $T$, so its fundamental-group class is the identity. Passing to the abelianization and writing additively yields

```math
l(A_2T)+l(B_1T)-l(B_2T)-l(A_1T)=0.
```

This is exactly $l(\partial_2T)=0$ with the cubical sign convention. Extend linearly to all 2-chains. Since constant 1-cubes represent trivial loops, $l$ descends to $l'$ on normalized chains. Every normalized 1-boundary therefore belongs to $\ker l'$, proving (7.4). Combined with the reverse inclusion in the text, the two quotient maps have the same kernel and induce the claimed isomorphism between the abelianized fundamental group and first homology.
