# 3.1

**Label:** 3.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-s01-ex01-exercises.tex#L5) · [Earlier occurrence](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-dirichlet-characters.tex#L35)

## Solution

Write $m=f_\chi,n=f_\psi$. The Chinese remainder theorem identifies the units modulo $mn$ with the product of the two unit groups. The product character there is $(a,b)\mapsto\chi(a)\psi(b)$. If it factors through a divisor $d=d_1d_2$ with $d_1\mid m,d_2\mid n$, restricting successively to $(a,1)$ and $(1,b)$ shows that the factors descend to $d_1,d_2$. Primitivity forces $d_1=m,d_2=n$. Since the conductor divides any defining modulus, it equals $mn$.
