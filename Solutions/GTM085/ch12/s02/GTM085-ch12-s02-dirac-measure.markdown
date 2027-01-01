# 12.2.3 (Dirac measure)

**Label:** 12.2.3 (Dirac measure)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s02-definition-and-examples-of-distributions-and-measures.tex#L50-L55) · [Functions as distributions](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s02-definition-and-examples-of-distributions-and-measures.tex#L13-L22)

Point evaluation satisfies $|\varepsilon_x(u)|\leq\|u\|_\infty$, so it is a measure in the stated functional sense. If some $f\in L^1$ generated it, testing against the smooth functions $u(t)=e^{-int}$ would give

```math
\widehat f(n)=\int f(t)e^{-int}\,dm(t)=e^{-inx}
```

for every integer $n$. The left side tends to zero as $|n|\to\infty$ by Riemann–Lebesgue, whereas the right side always has modulus one. This contradiction proves $\varepsilon_x\notin L^1$.
