# Chapter 17 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L263)

**Status:** Solved

From $ax=xb$ we obtain $(z1-a)x=x(z1-b)$. Whenever both factors are invertible, multiplying on the left by $R_a(z)$ and on the right by $R_b(z)$ yields $R_a(z)x=xR_b(z)$. Choose an envelope of $\sigma(a)\cup\sigma(b)$ in the domain of $f$. It serves for each separate spectrum. Multiplication by $x$ on either side is bounded, so integration gives

$$f(a)x=\frac1{2\pi i}\int_\gamma f(z)R_a(z)x\,dz=x f(b).$$

If $x$ is invertible then $b=x^{-1}ax$. The identity $z1-b=x^{-1}(z1-a)x$ gives equality of spectra, so a neighborhood of $\sigma(a)$ suffices and the preceding relation gives $f(b)=x^{-1}f(a)x$.

For disjoint spectra choose disjoint open neighborhoods of these compact sets. Define $f$ to be one on the first and zero on the second. This locally analytic function gives $f(a)=1$ and $f(b)=0$ by restriction independence. The intertwining relation becomes $x=0$. Conversely zero always intertwines the elements.
