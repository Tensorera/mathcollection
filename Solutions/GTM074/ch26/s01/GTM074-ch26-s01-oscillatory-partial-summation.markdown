# 26 SUMS OF THREE PRIMES

**Label:** §26 — Verification of equation (3)

**Status:** Solved

[Source, lines 71–85](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch26-sums-of-three-primes.tex#L71-L85)

Write $a_k=\chi(k)\Lambda(k)$, $A(u)=\sum_{k\le u}a_k=\psi(u,\chi)$ and $e(t)=e^{2\pi it}$. For each $k\le N$,

$$e(k\beta)=e(N\beta)-2\pi i\beta\int_k^N e(u\beta)\,du.$$

Multiply by $a_k$ and interchange the finite sum and integral. This gives $e(N\beta)\psi(N,\chi)-2\pi i\beta\int_1^Ne(u\beta)\psi(u,\chi)\,du$ exactly. Endpoints in the finite sum have no effect on the ordinary integral. The absolute value is bounded by $|A(N)|+2\pi|\beta|\int_1^N|A(u)|\,du$, explaining the factor $1+|\beta|N$ when a uniform bound for the partial sums is used.
