# Chapter III, §2 — The group $\operatorname{Hom}(A,B)$

**Label:** Chapter III, §2, verification that Hom(A, B) is a commutative group

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex06-exercises.tex#L43)

**Status:** Solved

For homomorphisms $\chi,\psi:A\to B$ define $(\chi\psi)(a)=\chi(a)\psi(a)$. Since $B$ is commutative,

```math
(\chi\psi)(ab)=\chi(a)\chi(b)\psi(a)\psi(b)=\chi(a)\psi(a)\chi(b)\psi(b).
```

This proves closure. Associativity and commutativity hold pointwise by the corresponding laws in $B$. The constant map $a\mapsto1_B$ is the identity, and the inverse of $\chi$ is $a\mapsto\chi(a)^{-1}$, again a homomorphism by commutativity of $B$. Thus the stated set is an abelian group. In the definition on line 43 the printed superscript $x$ represents $\chi$.
