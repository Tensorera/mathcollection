# Chapter 19 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L259)

**Status:** Solved

Uniqueness gives linear independence and linear coordinate maps. To establish their continuity, let $W$ consist of scalar sequences $a$ whose sums $s_N(a)=\sum_{n=0}^Na_nx_n$ converge weakly to a vector $S(a)\in E$. Give $W$ the norm $\sup_N\|s_N(a)\|$, finite by uniform boundedness applied to the canonical images of the weakly convergent sums in $E^{**}$. Independence gives definiteness. The weak lower semicontinuity of norm, or the dual norm formula, gives $\|S(a)\|\le\|a\|_W$.

To prove completeness, let $a^k$ be Cauchy in $W$. Its partial sums converge uniformly in $N$ to some $s_N$, and $S(a^k)$ converges in norm to some $x\in E$. Since the lines $\mathbb Cx_n$ are closed, successive differences of $s_N$ recover a scalar sequence $a$ with $s_N=s_N(a)$. For each $f\in E^*$,

$$|f(s_N-x)|\le\|f\|\sup_m\|s_m-s_m(a^k)\|+|f(s_N(a^k)-S(a^k))|+\|f\|\|S(a^k)-x\|.$$

Choose $k$ large and then $N$ large. Thus $s_N\rightharpoonup x$, proving completeness. This weak-limit adaptation of Proposition 19.7 avoids presupposing norm convergence.

The weak basis hypothesis makes $S$ a bounded bijection. Its bounded inverse followed by coordinate extraction gives bounded $\alpha_n$, since $|a_n|\|x_n\|\le2\|a\|_W$. Uniqueness gives $\alpha_m(x_n)=\delta_{mn}$. The closed span is all of $E$ since it is weakly closed and contains every partial sum. The expansion operators are pointwise norm bounded by weak convergence, hence uniformly bounded. Corollary 19.11 proves the Schauder basis assertion.

For symmetric bilateral weak convergence use the same proof with $s_N=\sum_{|n|\le N}a_nx_n$. Differences lie in the closed two-dimensional spans of $x_n,x_{-n}$, with continuous coordinate recovery as in M. For primary weak convergence use the pair of one-sided weakly convergent partial sum sequences with the maximum supremum norm. The preceding completeness argument applies to each side separately, and their two weak limits add to a bounded summation map. In both cases bounded inversion gives continuous coordinates. Symmetric sums or the sums of the two bounded one-sided families are pointwise bounded, respectively. Uniform boundedness and N now give norm bases in the same conventions.
