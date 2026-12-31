# §9.5 Equilibrium states for exponentially decreasing variations

**Label:** §9.5 Equilibrium states for exponentially decreasing variations

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L96)

For the finite-alphabet two-sided full shift, the exponential variation bound makes $f$ Hölder continuous for the standard exponential symbolic metric. Indeed, when the first disagreement in absolute coordinate index is $m\geq1$, the difference is bounded by $C\alpha^m=C(2^{-m})^{\log(1/\alpha)/\log2}$. Increase the constant to handle $m=0$.

Invoke the classical Bowen–Ruelle equilibrium theorem for Hölder potentials on a topologically mixing shift of finite type. Its hypotheses hold because the full adjacency matrix is primitive. It gives a unique equilibrium state with the Gibbs cylinder estimates. The Bernoulli theorem for Hölder Gibbs measures on mixing shifts of finite type gives the stated Bernoulli automorphism property.

For the assertion about equal states, if $f-g=c+h\circ T-h$, every invariant probability integrates the difference to $c$. Theorem 9.13(v) gives equal equilibrium states. Conversely, suppose the Gibbs measures agree. The two Gibbs estimates on an $n$-cylinder about $x$ imply

$$|S_n(f-g)(x)-n(P(T,f)-P(T,g))|\leq C_0$$

with $C_0$ independent of $x,n$. For a periodic point $x$ of period $r$, apply this to $n=lr$ and divide by $l\to\infty$. Every periodic sum of $f-g-(P(T,f)-P(T,g))$ is zero. The Livšic theorem for Hölder functions on transitive shifts of finite type now gives a continuous $h$ with this difference equal to $h\circ T-h$. This proves the equivalence using the named Gibbs, Bernoulli and cohomology theorems. Density of the relevant potentials follows from uniform approximation by finite-coordinate functions.
