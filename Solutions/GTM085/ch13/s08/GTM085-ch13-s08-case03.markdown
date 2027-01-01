# 13.8.1(3)

**Label:** 13.8.1(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L196) · [Exercise 13.12](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L159-L172)

Here $p=p_0/t$, $q=q_0/t$ and $r=q_0/p_0=q/p\geq1$. Assume the endpoint constants are positive, since a zero bound makes the conclusion immediate. For $b>0$ use the truncation at $a=b/A_1$. The capped part has $\|Tf_{1,a}\|_\infty\leq b$. Therefore

```math
D_{Tf}(2\kappa b)\leq D_{Tf_{2,a}}(b)\leq A_0^{q_0}b^{-q_0}\left(\int_{|f|>b/A_1}|f|^{p_0}\,d\mu\right)^r.
```

The layer-cake formula bounds $\|Tf\|_q^q$ by $q(2\kappa)^q A_0^{q_0}I$, with $I$ the integral of the last parenthesis to power $r$ against $b^{q-q_0}db/b$. Minkowski's integral inequality gives

```math
I^{1/r}\leq\int_X |f|^{p_0}\left(\int_0^{A_1|f|}b^{q-q_0}\frac{db}{b}\right)^{1/r}d\mu
=\frac{A_1^{(q-q_0)/r}}{(q-q_0)^{1/r}}\int_X|f|^p\,d\mu,
```

since $p_0+(q-q_0)/r=p$. Raising to power $r$ and taking the $q$th root proves $\|Tf\|_q\leq2\kappa(q/(q-q_0))^{1/q}A_0^tA_1^{1-t}\|f\|_p$.
