# Chapter 19 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L275-L305)

**Status:** Solved

**(i)** Uniqueness implies $x_\gamma\ne0$, linear independence and linearity of the coefficient maps. Let $L$ consist of families $a$ for which $a_\gamma x_\gamma$ is summable, and write $s_D(a)=\sum_{\gamma\in D}a_\gamma x_\gamma$. For each $f\in E^*$ scalar summability gives $\sum_\gamma|a_\gamma f(x_\gamma)|<\infty$. Thus the canonical images of all $s_D(a)$ are pointwise bounded on $E^*$. Uniform boundedness gives $\|a\|_L=\sup_D\|s_D(a)\|<\infty$. Singleton sets give $|a_\gamma|\|x_\gamma\|\le\|a\|_L$, proving definiteness, and the other norm laws follow from linearity.

If $a^k$ is Cauchy in this norm, the singleton estimates give coordinate limits $a_\gamma$. For $k,l$ sufficiently large, $\sup_D\|s_D(a^k)-s_D(a^l)\|<\varepsilon$. Letting $l\to\infty$ for each finite $D$ gives $\sup_D\|s_D(a^k)-s_D(a)\|\le\varepsilon$. Outside a finite exceptional set for $a^k$, every finite tail of $a$ thus has norm at most $2\varepsilon$. Completeness of $E$ gives $a\in L$ and the uniform estimate gives $a^k\to a$. The summation map $L\to E$ is a bounded bijection, so its inverse is bounded. Composing with each singleton coordinate proves continuity of $\alpha_\gamma$. The expansion of $x_{\gamma''}$ supported at $\gamma''$ gives $\alpha_{\gamma'}(x_{\gamma''})=\delta_{\gamma'\gamma''}$. The source repeats $\gamma'$ on the left where the vector needs index $\gamma''$.

**(ii)** If $X$ is an indexed basis, its closed span is $E$ and biorthogonality identifies the given functionals with the coefficients by applying them to the limiting expansion. Part (i) gives $\sup_D\|E_Dx\|<\infty$ for every $x$, so uniform boundedness gives a common operator bound. Conversely let the common bound be $C$ and suppose the finite span is dense. Given a finite combination $y$, every $D$ containing its support satisfies $E_Dy=y$. Thus $\|E_Dx-x\|\le(C+1)\|x-y\|$ eventually. Density proves indexed convergence to $x$. Applying $\alpha_\gamma$ to any expansion determines its coefficient uniquely.
