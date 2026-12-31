# Chapter VI, §3, (3.3), verification of the crossed homomorphism

**Label:** Chapter VI, §3, (3.3), verification of the crossed homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s03-computations-and-examples.tex#L133)

**Status:** Solved

Use the reduced singular complex in which all vertices equal the base point. Define $\phi(\xi)=f(u)$ for a loop with $\sigma_u^{-1}=\xi$. The preceding triangle calculation proves this is independent of the representative.

Choose loops on edges $01,12$ corresponding in the chapter's notation to $\alpha,\beta$, and take their concatenation on edge $02$. The resulting boundary map extends across a triangle because its boundary word cancels. Denote the extension by $w$. The face classes satisfy $\xi_2=\alpha$, $\xi_0=\beta$, $\xi_1=\alpha\beta$. The cocycle identity on $w$ is

```math
0=\alpha f(\partial_0w)-f(\partial_1w)+f(\partial_2w).
```

It gives $\phi(\alpha\beta)=\phi(\alpha)+\alpha\phi(\beta)$. Thus $\phi$ is crossed. For every one-simplex in the reduced complex, $\hat\phi(u)=\phi(\sigma_u^{-1})=f(u)$ by construction. Hence every cocycle arises from a crossed homomorphism, proving the remaining surjectivity in (3.3).
