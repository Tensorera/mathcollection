# Theorem 6.31, formal adjoints

**Label:** Theorem 6.31, formal adjoints

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s04-differential-operators-on-l-2-a-b-with-constant-coefficients.tex#L272) · [Differential expression](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s04-differential-operators-on-l-2-a-b-with-constant-coefficients.tex#L138) · [Endpoint traces](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s04-differential-operators-on-l-2-a-b-with-constant-coefficients.tex#L112)

Let $f\in W_{2,n}^0(a,b)$ and $g\in W_{2,n}(a,b)$. On a compact interior interval $[c,d]$ integrate $\int_c^d\bar f(-i)^ng^{(n)}$ by parts $n$ times. The integral remaining is $i^n\int_c^d\overline{f^{(n)}}g$, and the boundary contribution is

```math
(-i)^n\sum_{j=0}^{n-1}(-1)^j[\overline{f^{(j)}}g^{(n-1-j)}]_c^d.
```

At each finite endpoint the traces of the displayed derivatives of $f$ vanish by its domain definition. At an infinite endpoint the derivatives of both functions through order $n-1$ tend to zero by Theorem 6.27. The integrals converge absolutely by Schwarz. Letting $c\downarrow a,d\uparrow b$ proves $\langle f,T_ng\rangle=\langle S_nf,g\rangle$. Thus $S_n\subseteq T_n^*$, and likewise $T_n\subseteq S_n^*$ since the zero-trace domain contains the dense test-function space.
