# 13.5.5 (kernel estimates and (13.5.5))

**Label:** 13.5.5 (kernel estimates and (13.5.5))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s05-the-theorem-of-hausdorff-young.tex#L108-L129)

Write $\varepsilon=\varepsilon_j$ and use normalized Haar measure. For sufficiently small $\varepsilon$, the overlap of the arc $A=(-\varepsilon/2,\varepsilon/2)$ and its translate by $x$ has length $(\varepsilon-|x|)_+$ for the representative $|x|\leq\pi$. Since $A$ is symmetric, the normalized convolution in the source is

```math
k_j(x)=\frac{2\pi}{\varepsilon^2}(\varepsilon-|x|)_+.
```

Thus $0\leq k_j\leq2\pi/\varepsilon$, it vanishes outside $U_j$, and $\int k_j\,dm=1$. Consequently $\|k_j\|_s\leq(2\pi/\varepsilon)^{1-1/s}$ for $1\leq s\leq\infty$, by integrating $k_j^s\leq\|k_j\|_\infty^{s-1}k_j$ in the finite case. Finitely many initial radii may be discarded in this limiting argument.

The transform is $\kappa_j(n)=[\sin(n\varepsilon/2)/(n\varepsilon/2)]^2$ for $n\ne0$ and one at zero, by the coefficient product rule. Hence $\kappa_j\in\ell^1$, $|\kappa_j|\leq1$ and $\kappa_j(n)\to1$ pointwise. If $2<q\leq\infty$ put $1/s=1/2-1/q=c$, so $2\leq s<\infty$. Hausdorff–Young on $L^{s'}$ yields $\|\kappa_j\|_s\leq\|k_j\|_{s'}\leq B\varepsilon^{-1/s}=B\varepsilon^{-c}$. When $q=\infty$, $s=2$ and this is Parseval. The strict inequality $s>2$ printed before (13.5.5) therefore needs equality allowed at that endpoint.
