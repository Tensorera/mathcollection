# §4.9 Examples (4) — Kalikow's transformation

**Label:** §4.9 Examples (4) — Kalikow's transformation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-examples.tex#L68-L70)

Let $T$ be the fair binary two-sided shift on $X$, let $\varepsilon(x)=2x_0-1$, and define $S(x,y)=(Tx,T^{\varepsilon(x)}y)$ on the product of two independent copies. The undefined exponent $c(x)$ on line 70 is read as the sign function $\varepsilon(x)$ explicitly defined immediately afterwards.

The maps $S$ and $S^{-1}(u,v)=(T^{-1}u,T^{-\varepsilon(T^{-1}u)}v)$ are measurable because each is defined on two measurable branches. Direct substitution verifies both inverse identities. For a measurable rectangle $A\times B$, independence of the coordinates of the product space gives

```math
(m\times m)(S^{-1}(A\times B))=\int\chi_A(Tx)m(T^{-\varepsilon(x)}B)\,dm(x)=m(A)m(B).
```

Preservation extends from rectangles to the product sigma-algebra. Iteration gives $S^n(x,y)=(T^nx,T^{R_n(x)}y)$ where $R_n(x)=\sum_{j=0}^{n-1}(2x_j-1)$. Thus the first component supplies the independent fair increments of a simple random walk, and the second supplies independent fair scenery observed at its successive locations. This identifies the transformation exactly with Kalikow's $T,T^{-1}$ random-walk-in-random-scenery system.

Kalikow's theorem for this system, cited at line 68, establishes the Kolmogorov property and failure of the Bernoulli property. The explicit calculation verifies that its hypotheses and dynamical model apply to the source example. The deep non-Bernoulli conclusion is invoked from that theorem.
