# Chapter 18 · Closure of a self-conjugate subalgebra

**Label:** The central fact that we wish to verify is that if A is a self-conjugate, strongly separating subalgebra of $\mathcal{C}(X)$, then A is dense in $\mathcal{C}(X)$.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L534-L538)

**Status:** Solved

If $f_n,g_n\in A$ converge uniformly to $f,g$, then $af_n+bg_n\to af+bg$ uniformly. Moreover

$$\|f_ng_n-fg\|_\infty\le\|f_n\|_\infty\|g_n-g\|_\infty+\|g\|_\infty\|f_n-f\|_\infty\to0,$$

since a convergent sequence is bounded. Thus the uniform closure is a subalgebra. Conjugation is isometric, so $\overline{f_n}\to\overline f$ uniformly and the closure is self-conjugate. Functions witnessing point separation and nonvanishing remain present in the closure, which is therefore strongly separating. Applying the closed-algebra form of Stone–Weierstrass to this closure gives density. Conversely, a closed algebra satisfying the density assertion must equal the full space. This proves equivalence of the two formulations. The same argument without conjugation applies to real subalgebras.
