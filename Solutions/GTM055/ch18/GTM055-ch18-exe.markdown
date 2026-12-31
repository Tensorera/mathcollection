# Chapter 18 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L31)

**Status:** Solved

If $f_n\to f$ weakly, point evaluations give pointwise convergence. The canonical images $j(f_n)$ are pointwise bounded on the Banach space $C(X)^*$, so uniform boundedness and the canonical isometry give $\sup_n\|f_n\|_\infty<\infty$. Conversely, uniform boundedness and pointwise convergence to $f\in C(X)$ give $\int f_n\,d\mu\to\int f\,d\mu$ for every regular complex measure by dominated convergence with respect to its finite variation. Riesz representation then gives weak convergence.

For measures, uniform variation boundedness and setwise convergence imply weak-star convergence. The integrals converge first for Borel simple functions by linearity. Uniform approximation of a continuous function by such simple functions bounds the remaining errors by the uniform approximation error times $\sup_n\|\mu_n\|+\|\mu\|$. Thus the integrals converge for every continuous test function.

The printed converse for measures is false. On $X=[0,1]$, let $\mu_n=\delta_{1/n}$ and $\mu=\delta_0$. These regular probability measures have norm one and converge weak-star because $f(1/n)\to f(0)$ for every continuous $f$. But $\mu_n(\{0\})=0$ and $\mu(\{0\})=1$, so setwise convergence fails. Weak-star convergence does imply uniform variation boundedness by uniform boundedness on $C(X)$. The additional setwise condition cannot be inferred from continuous tests.
