# §10.3 Existence of equivalent invariant measures

**Label:** §10.3 Existence of equivalent invariant measures

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s03-quasi-invariant-measures.tex#L4)

For an invertible nonsingular map let $J=d(T_*m)/dm$. A measure $\mu=h\,m$ with $0<h<\infty$ almost everywhere is equivalent and sigma-finite. The change-of-variables identity gives $d(T_*\mu)/dm=(h\circ T^{-1})J$, so invariance is equivalent to $h=(h\circ T^{-1})J$ almost everywhere. It can be normalized to a probability exactly when $\int h\,dm<\infty$.

For a simple example without an equivalent invariant probability, let $X=\mathbb Z$, assign positive probability to every integer and let $Tj=j+1$. This is nonsingular and counting measure is equivalent and invariant. Invariance would force every singleton to have the same mass, which is impossible for an equivalent probability.

For an example with no equivalent invariant sigma-finite measure, take the binary adding machine on $X=\{0,1\}^{\mathbb N}$, identifying the first bit as least significant, with independent coordinates of probabilities $p,1-p$ where $0<p<1$ and $p\ne1/2$. Apart from null exceptional sequences, addition and subtraction of one change only finitely many coordinates. Decomposing by the finite carry length proves nonsingularity.

Suppose an equivalent invariant sigma-finite measure $\mu=h\,m$ existed, with $0<h<\infty$ almost everywhere. The transformation $R_j$ flipping only bit $j$ is piecewise a power $T^{2^{j-1}}$ on the zero-bit set and $T^{-2^{j-1}}$ on the one-bit set. Thus it preserves $\mu$. The Radon–Nikodym formula for this flip forces $h(R_jx)/h(x)$ to equal one of the two fixed reciprocal numbers $p/(1-p)$ and $(1-p)/p$, both different from one.

On the other hand $\log h$ is a finite measurable function. Approximate it in probability by a function of finitely many initial coordinates. For larger $j$ the approximating function is unchanged by $R_j$, and the densities of $(R_j)_*m$ relative to $m$ are uniformly bounded by $\max(p/(1-p),(1-p)/p)$. It follows by the triangle inequality that $\log h\circ R_j-\log h\to0$ in probability. This contradicts the fixed nonzero absolute logarithmic ratio. Thus no such sigma-finite invariant measure exists.
