# Chapter 15 · Example G.

**Label:** Example G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L484-L500)

**Status:** Solved

Write $R(\lambda)=(\lambda1-x)^{-1}$. If $R_0=R(\lambda_0)$ exists and $|h|\|R_0\|<1$, the factorization $((\lambda_0+h)1-x)=(\lambda_0 1-x)(1+hR_0)$ gives $R(\lambda_0+h)=\sum_{n\geq0}(-h)^nR_0^{n+1}$ by the Neumann series. Thus the resolvent set is open and the resolvent is norm analytic there, with derivative $-R(\lambda)^2$.

For $|\lambda|>\|x\|$ the expansion $R(\lambda)=\sum_{n\geq0}x^n/\lambda^{n+1}$ converges in norm and tends to zero as $|\lambda|\to\infty$. In the coordinate $w=1/\lambda$ the series $\sum_{n\geq0}x^nw^{n+1}$ is analytic at zero, proving removability at infinity. The spectrum is closed and bounded, hence compact.

If the spectrum were empty, every $f\circ R$ with $f\in\mathcal A^*$ would be entire and tend to zero at infinity. It would be bounded, so Liouville's theorem would make it identically zero. Separation by the dual then gives $R(\lambda)=0$ everywhere, impossible for an inverse in a nonzero unital algebra. This proves spectral nonemptiness, with the usual convention $1\ne0$. Taking the algebra of bounded operators on a nonzero Banach space gives the stated operator result.
