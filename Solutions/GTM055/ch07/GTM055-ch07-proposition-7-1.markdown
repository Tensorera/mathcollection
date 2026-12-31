# Chapter 7 · Proposition 7.1.

**Label:** Proposition 7.1.

[Embedded proof completion](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L260-L276) · [Integral axioms](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L155-L171)

**Status:** Solved

Axiom (L1) gives $|f|\in\mathcal L$ whenever $f\in\mathcal L$. For nonnegative $f\in\mathcal L$, comparison with zero gives $L(f)\ge0$. For real $f$, its positive and negative parts belong to $\mathcal L$ by domination by $|f|$, so $L(f)=L(f^+)-L(f^-)$ is real. For real $f\le g$, positivity of $L(g-f)$ proves monotonicity.

For complex $f=u+iv$ the real functions $u,v$ and the conjugate $\bar f$ are measurable and dominated in modulus by $|f|$. They therefore belong to $\mathcal L$. Since $L(u),L(v)$ are real, complex linearity gives $L(f)=L(u)+iL(v)$ and $L(\bar f)=L(u)-iL(v)=\overline{L(f)}$. This also gives the asserted identities for real and imaginary parts.

For real integrable $f,g$, the functions $(f+g\pm|f-g|)/2$ belong to $\mathcal L$ by linearity and absolute-value closure. They are $f\vee g$ and $f\wedge g$ respectively, proving the lattice assertion.

Finally $\sigma(f,g)=L(|f-g|)$ is nonnegative, symmetric and zero on the diagonal. The pointwise triangle inequality and monotonicity yield $\sigma(f,h)\le\sigma(f,g)+\sigma(g,h)$. This proves the pseudometric axioms. Its convergence condition is exactly $L(|f_n-f|)\to0$, the definition of convergence in the mean. Distinct functions may have pseudodistance zero, as occurs for functions differing only on a null set.
