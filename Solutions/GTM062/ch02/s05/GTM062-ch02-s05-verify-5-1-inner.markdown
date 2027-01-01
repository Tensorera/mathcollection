# 5.1. Inner automorphisms (1)–(4)

**Label:** 5.1. Inner automorphisms (1)–(4)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss01-definitions.tex#L24)

**Status:** Solved

Let $x\iota_a=a^{-1}xa$. Then $(x\iota_a)\iota_b=b^{-1}a^{-1}xab=x\iota_{ab}$, proving the first identity and, on taking $b=a^{-1}$, the inverse identity. For $\phi\in\operatorname{Aut}G$,

```math
x(\phi^{-1}\iota_a\phi)=(a^{-1}(x\phi^{-1})a)\phi=(a\phi)^{-1}x(a\phi)=x\iota_{a\phi}.
```

**Source defect.** The last equality printed on line 27 has $x^{\iota_a\phi}$ on the right, which generally equals $(a\phi)^{-1}(x\phi)(a\phi)$. It should have $x^{\iota_{a^\phi}}$, in agreement with (1) on line 33. Taking $a=e$ and a nonidentity $\phi$ already disproves the printed equality.

The first two identities show that the inner automorphisms form a subgroup, and the last shows normality in $\operatorname{Aut}G$. Thus the quotient in (3) exists. The epimorphism $a\mapsto\iota_a$ has kernel precisely the elements commuting with every $x$, namely $C(G)$. The first isomorphism theorem gives $\operatorname{Inn}G\simeq G/C(G)$. For abelian $G$ the inner subgroup is trivial, yielding $\operatorname{Out}G\simeq\operatorname{Aut}G$.
