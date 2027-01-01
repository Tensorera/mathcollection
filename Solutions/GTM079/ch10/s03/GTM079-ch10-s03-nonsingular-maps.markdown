# §10.3 Quasi-invariance and differentiable maps

**Label:** §10.3 Quasi-invariance and differentiable maps

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s03-quasi-invariant-measures.tex#L4)

The one-sided nonsingularity condition is $T_*m\ll m$, equivalently $m(B)=0\Rightarrow m(T^{-1}B)=0$. Invariance implies this immediately. Continuous differentiability alone does not. For $T(x)=0$ on the unit interval the null set $\{0\}$ has preimage the entire interval, contradicting the assertion in the source.

A sufficient hypothesis for smooth volume is that the derivative be nonsingular almost everywhere. On the regular set the inverse function theorem supplies countably many neighborhoods on which $T$ has a $C^1$ local inverse. Each inverse takes null sets to null sets by local Lipschitz continuity. Add the null critical set to conclude that the preimage of any null set is null. In particular a $C^1$ diffeomorphism preserves the null class in both directions. A map need not preserve the probability itself. For example $T(x)=x^2$ on $[0,1]$ is nonsingular for Lebesgue measure by the preceding argument but the preimage of $[0,1/4]$ has length $1/2$.

In fact for normalized Riemannian volume (including interval length) the derivative condition is necessary too. Let $C$ be the critical set. In equal dimensions Sard's theorem requires only $C^1$ and gives volume zero for $T(C)$ (on the interval the two endpoints may be handled separately). This image is compact, hence Borel. Since $C\subset T^{-1}(T(C))$, nonsingularity forces $C$ to be null. The criterion also holds for any equivalent probability because the null sets are unchanged.

For the arbitrary probability in the opening sentence even a diffeomorphism can fail the condition. With $m=\delta_0$ on $[0,1]$ and $T(x)=1-x$, the null set $\{1\}$ has preimage of mass one. Finally, the one-sided definition here does not imply the later two-sided condition even for a bimeasurable bijection. On $\mathbb Z$ give $n\geq0$ mass $2^{-n-1}$ and negative integers mass zero. Translation by one sends the support into itself, so null sets have null preimages, yet $\{0\}$ has positive mass and null preimage.
