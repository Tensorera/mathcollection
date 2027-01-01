# 27 THE LARGE SIEVE

**Label:** §27 — Gallagher's integration-by-parts identity

**Status:** Solved

[Source, lines 253–260](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch26-s27-the-large-sieve.tex#L253-L260)

For $f\in C^1[0,1]$ integrate the two terms separately. The first is $\int_0^xuf'(u)\,du=xf(x)-\int_0^xf(u)\,du$. The second is $\int_x^1(u-1)f'(u)\,du=(1-x)f(x)-\int_x^1f(u)\,du$. Adding these and $\int_0^1f(u)\,du$ gives $f(x)$, including at both endpoints.

At the midpoint both derivative weights have magnitude at most $1/2$. Rescaling to an interval $I$ of length $\delta$ centered at $a$ gives $|f(a)|\le\delta^{-1}\int_I|f|+\tfrac12\int_I|f'|$. For $f=S^2$ this becomes $|S(a)|^2\le\delta^{-1}\int_I|S|^2+\int_I|SS'|$, valid also for complex $S$.
