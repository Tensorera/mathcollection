# Theorem 4.31 (Ornstein)

**Label:** Theorem 4.31 (Ornstein)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L110-L114) · [Concrete example](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-examples.tex#L68-L70)

The existence assertion can be obtained from the concrete Kalikow example given later in this section. Let $\sigma$ denote the two-sided fair binary shift and let $\varepsilon(x)=2x_0-1$. On the product of two independent such shift spaces define $S(x,y)=(\sigma x,\sigma^{\varepsilon(x)}y)$.

The inverse is $(u,v)\mapsto(\sigma^{-1}u,\sigma^{-\varepsilon(\sigma^{-1}u)}v)$. Both maps are measurable by their two branches. For bounded measurable $F$, integrate first in $y$. Each possible shift of $y$ preserves its product law, so $\int F(\sigma x,\sigma^{\varepsilon(x)}y)\,dm(y)=\int F(\sigma x,y)\,dm(y)$. Integration in $x$ proves product-measure preservation.

Kalikow's theorem on the fair $T,T^{-1}$ random-walk-in-random-scenery transformation states that this system is Kolmogorov and is not Bernoulli. Its hypotheses are exactly the independent fair binary increments, independent fair binary scenery and the two-sided shift just specified. It therefore supplies a witness to Theorem 4.31. This uses the named deep result about the concrete example, rather than reproducing Ornstein's inductive construction.
