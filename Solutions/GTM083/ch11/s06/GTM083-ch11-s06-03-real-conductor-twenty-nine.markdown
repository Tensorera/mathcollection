# 11.3

**Label:** 11.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s06-ex01-exercises.tex#L25)

## Solution

Let $F=\mathbb Q(\zeta_{29})^+$, a cyclic field of degree 14, and let $K=\mathbb Q(\sqrt{29})$ be its quadratic subfield.

**(a)** Theorem 10.4(b) gives $2\nmid h_K$ since $K/\mathbb Q$ is a quadratic extension ramified at only one finite prime. Now $F/K$ is cyclic of prime degree seven, so the only proper intermediate field including the base is $K$. Apply Theorem 10.8 with group prime two. The order of two modulo seven is three. Hence the two-rank of the class group of $F$ is a multiple of three. If nonzero it is at least three, forcing $8\mid h_F$.

**(b)** The real cyclotomic discriminant formula gives $D_F=29^{13}$. Its Hilbert class field $H$ is totally real of degree $14h_F$ and has the same root discriminant $29^{13/14}<23$. If $h_F\ge3$, then $[H:\mathbb Q]\ge42$. The [degree 40 totally real discriminant bound](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch11-s04-odlyzko-s-bounds-on-discriminants.tex#L146) gives root discriminant at least $23.55$, impossible. Thus $h_F\le2$, and (a) rules out two. Therefore $h_{29}^+=1$.

For the concluding class-group statement, the relative class number calculation gives $h_{29}^-=8$, so the full class number is eight. The order-seven subgroup of the cyclotomic Galois group has fixed field of degree four with odd class number by Theorem 10.4(b). Applying Theorem 10.8 again forces two-rank three, hence the full group is $(\mathbb Z/2\mathbb Z)^3$.
