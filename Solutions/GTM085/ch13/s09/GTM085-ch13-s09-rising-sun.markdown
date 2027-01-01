# 13.9.1(4) (endpoint and mass identities)

**Label:** 13.9.1(4) (endpoint and mass identities)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L118-L166) · [Derivative remark](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L386) · [Exercise 13.14](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L188-L190)

**Source defect.** The displayed primitive in this passage integrates $f$, but the claimed endpoint mass $\alpha$, the derivative in the remark, and (13.9.10) require $\psi(x)=\int_{-\pi}^x r(t)\,dt$. With the printed $f$ the derivative is $f-\mu/2$ and the endpoint mass is one. Use the corrected primitive for the identities involving $r$ below. The endpoint-level argument itself works for either continuous primitive with the stipulated endpoint signs.

Extend $\theta$ to $\pi$ by its left limit and let $x_0$ be its largest zero. Then $\theta<0$ on $(x_0,\pi]$. The first component $(-\pi,x_0)$, when nonempty, has equal endpoint values zero. On $[x_0,\pi]$ define $M(x)=\max_{x\leq y\leq\pi}\theta(y)$. This is continuous by uniform continuity of $\theta$ and nonincreasing. The other components are those of $\{x:\theta(x)<M(x)\}$. On each component $(a,b)$ the function $M$ is constant. Indeed a maximizing point for $M(x)$ with $a<x<b$ cannot lie in $(x,b)$, because at such a point $\theta=M$. Thus the maximum remains available up to $b$, giving $M(x)=M(b)$. By continuity and equality of $\theta,M$ at the endpoints, $\theta(a)=\theta(b-0)$.

For the corrected primitive, absolute continuity gives $\theta'=r-\mu/2$ almost everywhere. The endpoint identity yields $\int_a^b r=(\mu/2)(b-a)$. At almost every point with $r>0$, one has $r>\mu$ and the derivative of $\theta$ exists and is positive. Such a point to the right of $x_0$ has a larger value immediately to its right and belongs to the open set, while points to the left already belong to its first component. Thus $r=0$ almost everywhere off $\Omega$. Summing gives $|\Omega|=2\alpha/\mu\leq2/\mu$ and $\int_{\Omega_i}(r-(\mu/2)1_\Omega)=0$ for each component.
