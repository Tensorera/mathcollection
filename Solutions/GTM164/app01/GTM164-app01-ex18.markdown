# GTM164 · Exercise A.18

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved
- **Statement issue:** The statement needs that h is completely multiplicative (with h(1)=1). For h(1)=2, h(n)=0 for n>1, the first formula gives g=2f and the second f=2g.

Let $h$ be completely multiplicative and $(\mu h)(d)=\mu(d)h(d)$.

```math
(h*(\mu h))(n)=\sum_{d\mid n}\mu(d)h(d)h\Big(\frac nd\Big)=h(n)\sum_{d\mid n}\mu(d)=\delta(n).
```

So $\mu h$ is the inverse of $h$. The first formula is $g=f\ast h$, the second is $f=g\ast (\mu h)$. If $g=f\ast h$, then $g\ast (\mu h)=f\ast (h\ast \mu h)=f$. If $f=g\ast (\mu h)$, then $f\ast h=g\ast (\mu h\ast h)=g$. $\blacksquare$
