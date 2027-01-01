# 13.8.2(1)

**Label:** 13.8.2(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L279-L285)

In the finite endpoint proof the integral version of Minkowski is applied with exponent $q_j/p_j$. This step requires $q_j/p_j\geq1$. If $p_j>q_j$ the required norm inequality fails in general. For example disjoint indicators of two sets of measure one have sum of $L^r$ quasi-norm $2^{1/r}>2$ when $0<r<1$. Thus the proof cannot use that step below exponent one.

The distinction $q_0\ne q_1$ makes the distribution-function integrals converge on opposite ends of the threshold range. With equal exponents the resulting integrands can be proportional to $1/b$. A concrete counterexample to dropping this distinction is the linear map from a one-point probability space to $(0,1)$ with Lebesgue measure given by $Tc(x)=c x^{-1/q}$ for any $1\leq q<\infty$. The input has norm $|c|$ for every exponent. Its output satisfies $D_{Tc}(b)=\min(1,|c/b|^q)$, so both weak endpoint bounds with output exponent $q$ hold. Yet $\int_0^1|Tc|^q=\infty$ for $c\ne0$. Thus the unrestricted equal-output-exponent version would be false.
