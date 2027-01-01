# GTM064 · Chapter 1 · 1.3.3. (verification)

- **Label:** 1.3.3. (verification)
- **Statement:** [§1.3.3, line 48](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch01-s03-new-ideas-about-representation.tex#L48)
- **Status:** Solved

The equation tags in [§1.3.2](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch01-s03-new-ideas-about-representation.tex#L29) are shifted. Use the four meanings specified in the prose following the displays, with $1\le p<\infty$ in (B) as in §1.3.3.

Fix $m\in\mathbb Z$ and write $L_m(h)=(2\pi)^{-1}\int_{-\pi}^{\pi}h(x)e^{-imx}\,dx$. Orthogonality gives $L_m(s_N)=c_m$ for $N\ge |m|$ and $L_m(\sigma_N)=(1-|m|/(N+1))c_m$ for those same indices. Both expressions tend to $c_m$.

In (A), continuity of $L_m$ in $L^1$ identifies this limit with $L_m(f)$. In (B), Hölder's inequality on the finite interval gives convergence in $L^1$, and in (C) uniform convergence does so directly. In (D) use the smooth periodic test function $e^{-imx}$. Thus each hypothesis forces every $c_m$ to equal $\widehat f(m)$, proving uniqueness.
