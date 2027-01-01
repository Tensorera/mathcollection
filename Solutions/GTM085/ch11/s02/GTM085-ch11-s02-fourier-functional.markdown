# 11.2.2 (verification of (11.2.6))

**Label:** 11.2.2 (verification of (11.2.6))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s02-the-structure-of-closed-ideals-and-related-topics.tex#L52-L78)

Use normalized Haar measure $dm(a)=da/(2\pi)$ and $T_ag(x)=g(x-a)$. Translation is strongly continuous and isometric on each of the spaces under consideration. Thus $\phi_g(a)=F(T_ag)$ is continuous, depends linearly on $g$, and satisfies $\|\phi_g\|_\infty\leq\|F\|\|g\|_E$.

For fixed integer $n$, the map $a\mapsto e^{-ina}T_ag$ is uniformly continuous into the Banach space $E$. Its tagged Riemann sums converge in $E$ because comparison with any refinement bounds the difference by the modulus of continuity at the original mesh, and any two partitions have a common refinement. Applying $F$ to the sums and passing to the limit gives $\widehat{\phi_g}(n)=F(\int e^{-ina}T_ag\,dm(a))$.

For continuous $g$ the sums converge uniformly in $x$ by joint uniform continuity on the compact torus squared, hence also in $E$. Substitution $u=x-a$ gives $\int g(x-a)e^{-ina}\,dm(a)=e^{-inx}\widehat g(-n)$. Finally both sides of $\widehat{\phi_g}(n)=\widehat g(-n)F(e_{-n})$ are bounded linear functionals of $g$, since $\|g\|_1\leq\|g\|_E$. Density of continuous functions finishes the proof. The phrase “fixed $\pi\in Z$” at line 78 must refer to the frequency $n$.
