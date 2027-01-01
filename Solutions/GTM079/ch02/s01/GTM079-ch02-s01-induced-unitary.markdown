# Theorem 2.3 (a)–(c)

**Label:** Theorem 2.3 (a)–(c)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L60-L74)

Use $\Phi:\widetilde{\mathcal B}_2\to\widetilde{\mathcal B}_1$, as required by the direction of $V$ and Definition 2.2. Line 60 repeats the source algebra in the codomain.

For a simple function written on a finite partition as $f=\sum_jc_j\chi_{B_j}$, put $Vf=\sum_jc_j\chi_{\Phi([B_j])}$. Classes of partition cells remain disjoint and exhaustive modulo null sets. Passing to a common refinement proves independence of the representation and linearity. Zero-measure cells are irrelevant.

**(a)** On a common partition for $f,g$, the inner product is the sum of the products of their coefficients, with the second conjugated, weighted by the cell probabilities. Those probabilities are unchanged, so $V$ preserves inner products. It extends uniquely by density to an isometry on $L^2$. Applying the same construction to $\Phi^{-1}$ gives its inverse.

**(b)** A simple function and its image have the same essential supremum, since positive-measure partition cells retain their measures. Every bounded measurable function has simple approximants converging in essential supremum. Their images are uniformly Cauchy in that norm and consequently converge to a bounded function, which also equals the $L^2$ extension. The inverse satisfies the same argument.

**(c)** For simple functions a common partition makes multiplication coefficientwise, so $V(fg)=Vf\,Vg$. Approximate bounded $f,g$ uniformly by bounded simple functions $f_n,g_n$. The products $f_ng_n$ and $Vf_n\,Vg_n$ converge in essential supremum to $fg$ and $Vf\,Vg$, respectively, because the factors are uniformly bounded. Passing to the limit gives the requested identity.
