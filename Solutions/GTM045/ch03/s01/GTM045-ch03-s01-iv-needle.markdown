# IV. Geometric probabilities. — Application to the needle problem.

**Label:** IV. Geometric probabilities. — Application to the needle problem.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss02-geometric-probabilities.tex#L47)

**Status:** Solved

The acute angle $\alpha$ to the parallels is uniform on $[0,\pi/2]$ and independent of the endpoint offset modulo $r$, uniform on $[0,r)$. Direct the needle upwards. Its vertical projection has length $l\sin\alpha$, so the conditional crossing probability is $\min(1,l\sin\alpha/r)$. For $0\le l\le r$, integration against $2\,d\alpha/\pi$ gives $2l/(\pi r)$.

The restriction $l\le r$ is implicit in the enclosing circle and necessary for the unrestricted formula on line 48. For $l>r$ split the integral at $\arcsin(r/l)$ to obtain

```math
\frac2\pi\left[\frac lr-\sqrt{(l/r)^2-1}+\arccos(r/l)\right].
```
