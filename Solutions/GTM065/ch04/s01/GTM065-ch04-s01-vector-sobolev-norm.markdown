# Chapter IV, §1 — vector-valued Sobolev norm

**Label:** Chapter IV, §1 — vector-valued Sobolev norm

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L53)

The instruction to take the scalar Sobolev norm of the pointwise Euclidean length cannot hold literally for all orders. On the real line choose $\chi\in C_c^\infty$ nonnegative and equal to one near zero. The smooth vector function $f(x)=(x\chi(x),0)$ has length $|x|\chi(x)$. Its second distributional derivative contains $2\delta_0$, so the length is not in $W^2$ although both components of $f$ are smooth and compactly supported. Already for a single complex component, pointwise modulus also loses phase information needed for derivative estimates.

The standard well-defined extension is $\|f\|_s^2=\int(1+|y|^2)^s\sum_j|\hat f_j(y)|^2dy=\sum_j\|f_j\|_s^2$. This takes the Euclidean norm of the Fourier coefficient column inside the weighted integral. It gives the derivative characterization componentwise and is equivalent to the finite sum of component norms. Subsequent vector-bundle arguments use this interpretation. The unqualified pointwise-length prescription remains invalid.
