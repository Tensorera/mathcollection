# 12.6.8

**Label:** 12.6.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s06-convolutions-of-distributions.tex#L211-L218)

Conjugation and reflection preserve all derivative supremum norms of test functions, so the displayed definitions give continuous linear functionals of the test variable. In the distribution variable, reflection is linear and conjugation is conjugate-linear. They commute because $\overline{u(-t)}=\overline u(-t)$, so their composite $F^*$ is conjugate-linear and all three operations are involutions.

Testing with $e_{-n}$ gives

```math
\widehat{\overline F}(n)=\overline{\widehat F(-n)},\qquad
\widehat{\check F}(n)=\widehat F(-n),\qquad
\widehat{F^*}(n)=\overline{\widehat F(n)}.
```

For a measure, conjugation and reflection map the unit ball of $C(T)$ bijectively onto itself. Taking the supremum of the absolute functional values over that ball therefore gives $\|\overline\mu\|_1=\|\check\mu\|_1=\|\mu^*\|_1=\|\mu\|_1$. In particular all are measures. The repeated $\mu$ in the list at line 218 appears to stand for $\check\mu$, as the subsequent norm identity indicates.
