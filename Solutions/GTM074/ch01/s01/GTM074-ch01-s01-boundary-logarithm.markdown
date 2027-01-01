# 1 PRIMES IN ARITHMETIC PROGRESSION

**Label:** §1 — Logarithmic series on the unit circle

**Status:** Solved

[Source, lines 287–297](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-primes-in-arithmetic-progression.tex#L287-L297)

For $|z|<1$, integration of the geometric series from $0$ to $z$ gives $\sum_{n\ge1}z^n/n=-\log(1-z)$ on the principal branch. For $z=e^{i\theta}$ with $0<\theta<2\pi$, the partial sums of $z^n$ are bounded by $2/|1-z|$. Dirichlet's test gives convergence, and Abel's theorem identifies the sum with the radial limit. Since

$$1-e^{i\theta}=2\sin(\theta/2)e^{i(\theta-\pi)/2},$$

the sine factor is positive and the displayed argument lies between $-\pi/2$ and $\pi/2$. Consequently the sum is $-\log(2\sin(\theta/2))+i(\pi-\theta)/2$.
