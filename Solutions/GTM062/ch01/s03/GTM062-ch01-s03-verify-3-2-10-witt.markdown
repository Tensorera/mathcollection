# 3.2.10. Lemma. (17)

**Label:** 3.2.10. Lemma. (17)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss02-the-commutator-subgroup.tex#L253)

**Status:** Solved

With $[a,b]=a^{-1}b^{-1}ab$ and left-normed iterated commutators, put $F(a,b,c)=[a,b^{-1},c]^b$. Since $[a,b^{-1}]=a^{-1}bab^{-1}$, substitution gives

```math
F(a,b,c)=a^{-1}b^{-1}ac^{-1}a^{-1}bab^{-1}cb.
```

Cyclic substitution gives the other two factors

```math
F(b,c,a)=b^{-1}c^{-1}ba^{-1}b^{-1}cbc^{-1}ac,
\qquad F(c,a,b)=c^{-1}a^{-1}cb^{-1}c^{-1}aca^{-1}ba.
```

Canceling adjacent inverse pairs in the product of the first two factors gives $a^{-1}b^{-1}ac^{-1}a^{-1}cbc^{-1}ac$, which is exactly $F(c,a,b)^{-1}$. Their product with the third is therefore one, proving (17).

For the lemma, suppose $[A,B,C]$ and $[B,C,A]$ lie in the normal subgroup $H$. For $a\in A,b\in B,c\in C$, the first two factors of (17) belong to $H$, hence so does the third. Normality removes its conjugation by $a$. Replacing $a$ by $a^{-1}$ now gives $[[c,a],b]\in H$. In the quotient by $H$ every image of a generator $[c,a]$ centralizes the image of $B$. Since the centralizer is a subgroup, the whole image of $[C,A]$ centralizes the image of $B$, proving $[C,A,B]\le H$. Cyclic relabeling covers the other cases.
