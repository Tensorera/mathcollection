# Theorem 9.12

**Label:** Theorem 9.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s04-pressure-determines-m-x-t.tex#L32-L64)

Write $D(\mu)=\inf_f(P(T,f)-\int f\,d\mu)$. The variational principle gives $h_\mu(T)\leq D(\mu)$, and $D$ is upper semicontinuous as an infimum of continuous affine functions. If equality holds at $\mu_0$, then for $\mu_j\to\mu_0$ we have $\limsup h_{\mu_j}(T)\leq\limsup D(\mu_j)\leq D(\mu_0)=h_{\mu_0}(T)$.

Conversely assume upper semicontinuity at $\mu_0$. The set $C=\{(\mu,t):\mu\in M(X,T),\ 0\leq t\leq h_\mu(T)\}$ is convex by affinity of entropy. Its closure in the weak-star product topology is compact because all heights lie in $[0,h(T)]$. For $b>h_{\mu_0}(T)$, upper semicontinuity excludes $(\mu_0,b)$ from this closure. Strict separation gives $f\in C(X,\mathbb R)$ and $c\in\mathbb R$ such that

$$\sup_{(\mu,t)\in C}\left(\int f\,d\mu+ct\right)<\int f\,d\mu_0+cb.$$

Comparison with $(\mu_0,h_{\mu_0}(T))$ shows $c>0$. Divide by $c$ and use the variational principle on the left to obtain $P(T,f/c)-\int(f/c)\,d\mu_0<b$. Hence $D(\mu_0)\leq b$ for every such $b$. Let $b\downarrow h_{\mu_0}(T)$ to prove equality. This also resolves the malformed integral in the converted separation calculation.
