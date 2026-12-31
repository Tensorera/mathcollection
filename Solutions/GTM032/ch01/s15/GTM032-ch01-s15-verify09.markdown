# Chapter I, §15 — Module axioms for $P^*$

**Label:** Chapter I, §15, verification of the module axioms for P*

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L175) · [Module definition](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L161)

**Status:** Solved

Use multiplicative notation for the abelian group $P^*$. For $a=\sum m_ss$ and $b=\sum n_tt$ in $\mathbb Z[G]$ set $\rho\cdot a=\prod_s(\rho^s)^{m_s}$. Since each $s$ preserves products and inverses, $(\rho\sigma)\cdot a=(\rho\cdot a)(\sigma\cdot a)$. Addition of exponents gives $\rho\cdot(a+b)=(\rho\cdot a)(\rho\cdot b)$. Moreover

```math
(\rho\cdot a)\cdot b=\prod_{s,t}(\rho^{st})^{m_sn_t}=\rho\cdot(ab).
```

Finally $\rho\cdot1=\rho$ and $\rho\cdot0=1$. These are the right module laws. The printed axiom $x1=1$ on line 161 must read $x1=x$. Taken literally it fails for every nonidentity member of $P^*$.
