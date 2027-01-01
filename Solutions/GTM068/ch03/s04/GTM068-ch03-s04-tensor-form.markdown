# Section 3.4, verification after (3.3)

**Label:** Section 3.4, verification after (3.3)

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch03-s04-tensor-products-of-hilbert-spaces.tex#L46) · [Generators (3.1)](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch03-s04-tensor-products-of-hilbert-spaces.tex#L13) · [Form](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch03-s04-tensor-products-of-hilbert-spaces.tex#L39)

The displayed form on line 39 uses the unbound subscript $l$ on $c_l^*$. Read it as $c_j^*$ corresponding to the first summation index. Likewise the second tensor sum on line 49 should run over $k=1,\ldots,m$.

For a generator $r$ of (3.1) and a formal pair $(u,v)$, conjugate linearity in the first slot gives

```math
s(r,(u,v))=\sum_{j,k}\bar a_j\bar b_k\langle f_j,u\rangle_1\langle g_k,v\rangle_2-\left\langle\sum_j a_jf_j,u\right\rangle_1\left\langle\sum_k b_kg_k,v\right\rangle_2=0.
```

The product form on pairs is Hermitian and its extension by the indicated coefficients is sesquilinear, so the reversed pairing also vanishes. Finite linear combinations of generators exhaust $N$ and formal pairs span the other argument. Both pairings therefore vanish on $N$ against all of $F$, proving independence of the quotient representatives.
