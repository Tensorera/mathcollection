# 6.2

**Label:** 6.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch06-s06-ex01-exercises.tex#L12)

## Solution

Assume first $p\nmid m$. The product $P=\prod_i g(\chi_i)^{e_i}$ is a nonzero element of $\mathbb Q(\zeta_m,\zeta_p)$, even for negative exponents, by Lemma 6.1 and $g(1)=1$. The automorphisms over $\mathbb Q(\zeta_m)$ are exactly the maps $\rho_a$ fixing $\zeta_m$ and sending $\zeta_p$ to $\zeta_p^a$, for $a\in\mathbb F_p^\times$. In the defining sum change variables from $x$ to $ax$. This gives $\rho_a g(\chi_i)=\chi_i(a)^{-1}g(\chi_i)$ and hence

$$\rho_a(P)=P\left(\prod_i\chi_i(a)^{e_i}\right)^{-1}.$$

The fixed-field criterion now gives both directions of the requested equivalence.

## Source note

The statement needs $p\nmid m$, as in the surrounding discussion, or $m$ chosen as the least common multiple of the character orders. If arbitrary multiples are allowed, take $\mathbb F=\mathbb F_3$, the quadratic character, $e_1=1$ and $m=6$. Its Gauss sum belongs to $\mathbb Q(\zeta_6)$ but the character takes value $-1$ at two. Thus the assertion without the coprimality hypothesis is false.
