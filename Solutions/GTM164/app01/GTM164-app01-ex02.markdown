# GTM164 · Exercise A.2

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved

Let $(m,n)=1$. Every divisor $d$ of $mn$ is $d=d_1d_2$ with unique $d_1\mid m$, $d_2\mid n$, and $(d_1,d_2)=1=(\frac m{d_1},\frac n{d_2})$. So

```math
(f*g)(mn)=\sum_{d_1\mid m}\sum_{d_2\mid n}f(d_1)f(d_2)g\Big(\frac m{d_1}\Big)g\Big(\frac n{d_2}\Big)=(f*g)(m)(f*g)(n).
```

And $(f\ast g)(1)=f(1)g(1)=1$. $\blacksquare$
