# Chapter 15 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L75-L95)

**Status:** Solved

Let $s=\limsup_n\|x^n\|^{1/n}$ and $r=\max_{\lambda\in\sigma(x)}|\lambda|$, using compactness and nonemptiness of the spectrum in a nonzero unital Banach algebra. Problem 12M gives $r\leq s$. Suppose $s>0$ and $r<s$. Choose $t$ with $r<t<s$. On $|z|<1/t$, the element $1-zx$ is invertible, because for $z\ne0$ the scalar $1/z$ is outside the spectrum. The map $F(z)=(1-zx)^{-1}$ is analytic there by the local Neumann expansion, also at zero. Near zero it equals $\sum_{n\geq0}z^nx^n$, whose radius is $1/s$ by Problem F. The analytic continuation just obtained forces radius at least $1/t>1/s$, a contradiction. Hence $r=s$, and compactness gives a spectral point of modulus $s$. If $s=0$, the same equality follows from $0\leq r\leq s$.

Polynomial spectral mapping gives $r^n=r(x^n)\leq\|x^n\|$. Therefore $r\leq\liminf_n\|x^n\|^{1/n}\leq\limsup_n\|x^n\|^{1/n}=r$, proving existence of the limit and the formula. Applying this to the Banach algebra of bounded operators gives the asserted operator result. For the zero algebra the powers vanish and the formula holds with spectral radius defined as zero.
