# Semidirect Products

**Label:** Semidirect Products — associative law

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s08-semidirect-products.tex#L14-L20)

Abbreviate $n^{h^\alpha}$ by $n^h$. Because $\alpha$ is a homomorphism into the automorphism group with right composition, $(n^h)^k=n^{hk}$ and $(nm)^k=n^km^k$. For $a_i=(h_i,n_i)$ the first component of both bracketings is $h_1h_2h_3$. The second component of $(a_1a_2)a_3$ is

```math
(n_1^{h_2}n_2)^{h_3}n_3=n_1^{h_2h_3}n_2^{h_3}n_3,
```

which is precisely the second component of $a_1(a_2a_3)$. Thus multiplication is associative.

**Source defect.** The inverse at line 20 uses an undefined $h^x$. The multiplication rule gives $(h,n)^{-1}=(h^{-1},(n^{-1})^{h^{-1}})$ in the abbreviation above, since $(h^{-1})^\alpha=(h^\alpha)^{-1}$. Multiplication in either order gives $(1,1)$.
