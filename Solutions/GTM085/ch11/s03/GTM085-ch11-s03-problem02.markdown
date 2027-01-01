# 11.3.4, Problem 2

**Label:** 11.3.4, Problem 2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L137-L158)

Bounded active diameters preclude a counterexample, as in 11.3.4(b). Indeed if the bound is $D$, replace the Fejér weights on each active class by the weight at one representative. The change in the mean has norm at most $D/(N+1)$ times $\sum_{|n|\le N+D}|\widehat f(n)|$, which tends to zero by Riemann–Lebesgue. The modified mean lies in the span of the active class idempotents. Even unbounded separation does not suffice. For example, suppose all active pairs have the form $\{n,-n\}$ and the remaining active classes are singletons. The Fejér multiplier $(1-|n|/(N+1))_+$ is constant on every active pair. For every algebra element $f$, its Fejér mean is consequently a finite linear combination of the active class idempotents supplied by 11.3.2. These means converge to $f$ in $L^1$, proving synthesis in this case. More generally the same argument works for pairs symmetric about one fixed integer by centering the Fejér multiplier there, equivalently conjugating the Fejér operators by modulation.


**Construction.** The answer is yes. We construct $f\in L^1$ and $h\in C$ on successive disjoint intervals of positive frequencies. Each pair will have equal coefficients of $f$ and opposite coefficients of $h$. Nevertheless $\int f\overline h\,dm\ne0$.

For stage $j\ge0$ put $M=2^{j+1}$, $a=2^{-j}$, $N=M^4/16$, $b=1/(Na)$. On an interval of length $M^4$ use indices $n=n_0+\sum_{i=1}^4 k_i M^{i-1}$ with $0\le k_i<M$. Take balanced signs $s(k)$ with
$\|\sum_{k<M}s(k)e_k\|_\infty\le 2\sqrt M$.
Indeed start with $P=Q=1$ and repeatedly replace the length-$l$ polynomials by $P+e_l Q,P-e_l Q$. The sum of squared moduli doubles each time. At length $M/2$ use $(1-e_{M/2})P$ for the balanced polynomial.

Writing $s_i=s(k_i)$ prescribe
```math
\widehat f(n)=\frac a4\sum_i s_i,\qquad
\widehat h(n)=-\frac b4\sum_{i<l<r}s_i s_l s_r.
```
For each sign $\sigma=\pm1$ there are $N$ incoming positions (all signs $\sigma$) with values $(\sigma a,-\sigma b)$ and $4N$ outgoing positions (three signs $\sigma$) with values $(\sigma a/2,\sigma b/2)$. The remaining positions have both values zero. Thus this block contributes zero to the pairing.

Next use a separate interval of length $20N$ for each $\sigma$, with $\widehat f=\sigma a/2$ throughout. On $4N$ incoming positions set $\widehat h=-\sigma b/2$, and on $16N$ outgoing positions set $\widehat h=\sigma b/8$. Again the contribution is zero. Match incoming positions bijectively to the preceding outgoing positions of the same sign. The new outgoing positions match the next stage's first incoming positions since $N$ increases sixteenfold, $a$ halves and $b$ decreases eightfold. Start the whole construction with one extra frequency per sign with values $(\sigma,\sigma)$ matching the first incoming positions ($N=a=b=1$ initially). These two frequencies contribute $2$.

Here are the convergence details. In the first block the polynomial for each sign monomial factors, up to modulation, into four dilated polynomials, signed on the indicated digits and ordinary sums $D_M=\sum_{k<M}e_k$ elsewhere. The $h$ block therefore has sup norm $O(b M^{5/2})$. The $f$ block has $L^1$ norm $O(a\sqrt M(1+\log M)^3)$. Indeed the integral of the product of any three unsigned absolute factors is at most $[C(1+\log M)]^3$. Integrate successively from the lowest digit, averaging over the $M$ preimages under $t\mapsto Mt$ on the circle. Higher factors are constant on these fibers and the average of $|D_M|$ is uniformly $O(1+\log M)$ by the geometric sum bound $\min(M,C/\operatorname{dist}(t,2\pi\mathbb Z))$ and the harmonic sum. Missing factors are replaced by one.

The separate intervals cost $O(a(1+\log(20N)))$ in $L^1$. To arrange small sup norm for $h$, split each interval into consecutive groups of five and independently choose one uniformly random incoming position per group. After removing modulation and dividing by $b$, each group at fixed $t$ is centered and bounded by one. With $L=20N$, Hoeffding's inequality on real and imaginary parts gives probability at most $4\exp(-c u^2/L)$ of modulus exceeding $u$ for the sum. On a uniform grid of $L^3$ points the union bound thus gives a choice bounded by $C\sqrt{L\log L}$ everywhere on the grid. The derivative is bounded by $L^2$ by summing absolute coefficients times frequencies, so the same order holds everywhere. Choose such an arrangement on each interval.

All these norm bounds are summable since $a=2/M$ and $b=8/M^3$. Hence the series converge in the claimed spaces, and pairing simultaneous partial sums through whole stages gives $\int f\overline h\,dm=2$ by frequency disjointness.

Finally take the closed convolution algebra of all integrable functions constant in Fourier coefficients on these pairs and zero in Fourier coefficients elsewhere. Each pair polynomial belongs to it, so its Rudin classes are precisely the pairs and the infinite unused set. Every idempotent has only finitely many nonzero coefficients, all one, hence pairs to zero with $h$. Their span is closed under convolution before taking closure, and its closure misses $f$.
