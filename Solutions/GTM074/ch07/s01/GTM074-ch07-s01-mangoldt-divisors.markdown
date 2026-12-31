# 7 THE DISTRIBUTION OF THE PRIMES

**Label:** §7 — Direct proof of the von Mangoldt divisor identity

**Status:** Solved

[Source, lines 57–63](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch07-the-distribution-of-the-primes.tex#L57-L63)

If $n=\prod_pp^{a_p}$, the divisors with nonzero von Mangoldt value are precisely $p^j$ with $1\le j\le a_p$. Each contributes $\log p$. Hence $\sum_{m\mid n}\Lambda(m)=\sum_pa_p\log p=\log n$. For $n=1$, both sides are zero. Summing over $n\le x$ and counting multiples of each $m$ also yields $\sum_{n\le x}\log n=\sum_{m\le x}\Lambda(m)\lfloor x/m\rfloor$.
