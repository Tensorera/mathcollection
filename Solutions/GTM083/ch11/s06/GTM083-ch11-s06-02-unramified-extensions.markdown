# 11.2

**Label:** 11.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s06-ex01-exercises.tex#L18)

## Solution

Let $K$ be one of the listed fields. Its absolute discriminant belongs to $\{4,8,3,7,11,19,43,67,163\}$. Suppose a nontrivial finite unramified extension exists, and take its normal closure $M$ over $K$. Each conjugate extension is unramified, and composita of unramified local extensions are unramified, so $M/K$ is still unramified.

Put $G=\operatorname{Gal}(M/K)$. The class number one hypothesis excludes every nontrivial abelian quotient of $G$ by class field theory. Thus $G$ is a nontrivial perfect group. A maximal proper normal subgroup gives a nonabelian simple quotient. The smallest possible order of a nonabelian simple group is 60, so $[M:\mathbb Q]=2|G|\ge120$.

The relative discriminant is trivial. Hence $D_M^{1/[M:\mathbb Q]}=D_K^{1/2}\le\sqrt{163}<12.77$. But $M$ is totally complex, and the [degree 120 discriminant bound](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s04-odlyzko-s-bounds-on-discriminants.tex#L149) gives $D_M^{1/[M:\mathbb Q]}\ge14.38$. This contradiction excludes every nontrivial finite unramified extension, including nonnormal ones. An infinite algebraic unramified extension would contain a nontrivial finite one and is excluded as well.
