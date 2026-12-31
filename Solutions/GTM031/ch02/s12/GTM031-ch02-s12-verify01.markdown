# Chapter II, §12, direct verification of the transpose anti-isomorphism

**Label:** Chapter II, §12, direct verification of the transpose anti-isomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch12-matrices-of-the-transpose.tex#L35)

**Status:** Solved

Over the commutative field $\Phi$, transposition is a bijection because $(A')'=A$. Entrywise,

```math
 [(A+B)']_{ij}=a_{ji}+b_{ji}=[A'+B']_{ij}.
```

For multiplication,

```math
 [(AB)']_{ij}=\sum_k a_{jk}b_{ki}=\sum_k b_{ki}a_{jk}=[B'A']_{ij}.
```

The middle equality uses commutativity of the field. Thus transpose preserves addition, reverses products and fixes the identity, proving the asserted ring anti-isomorphism.
