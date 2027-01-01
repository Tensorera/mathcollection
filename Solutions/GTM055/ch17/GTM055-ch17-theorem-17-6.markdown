# Chapter 17 · Theorem 17.6.

**Label:** Theorem 17.6.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L590-L608)

**Status:** Solved

Choose a countable measurable partition $X=\bigcup_n E_n$ with each $E_n$ of finite measure by taking successive differences of a finite-measure exhaustion. For $\varphi\in L_1^*$ put $C=\|\varphi\|$. Finite-measure duality gives densities $g_n$ for its restrictions to functions supported on $E_n$, with $\|g_n\|_\infty\le C$. Pasting on this countable partition defines measurable $g$ with $\|g\|_\infty\le C$, since the exceptional sets have null union.

For $f\in L_1$, the truncations $f_N=f\chi_{\cup_{n\le N}E_n}$ converge in $L_1$ by dominated convergence. Finite additivity of the integral and linearity give $\varphi(f_N)=\int f_Ng\,d\mu$. Both sides converge to the corresponding expressions for $f$, proving representation. The integral inequality gives $\|\varphi\|\le\|g\|_\infty$, hence equality. If two densities give the same functional, their restrictions agree almost everywhere on every $E_n$ by finite-measure uniqueness. The countable union of the exceptional sets is null, proving global uniqueness and the onto isometry.
