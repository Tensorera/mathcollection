# GTM176 · Problem 6-8

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**$\varphi$ is a local isometry.** $d_{\widetilde g}(\varphi(x),\varphi(y))=\lim d_{\widetilde g}(\varphi_i(x),\varphi_i(y))=d_g(x,y)$. So $\varphi$ is distance-preserving. The parts (b)–(e) of Problem 6-7 use only that $\varphi$ is a distance-preserving map (not that it is surjective), and here $\dim M=\dim\widetilde M$ because $\varphi_1$ is an isometry. So near each $p\in M$, $\varphi=\exp_{\varphi(p)}\circ\psi\circ\exp_p^{-1}$ with a linear isometry $\psi:T_pM\to T_{\varphi(p)}\widetilde M$, $\varphi$ is smooth, and $d\varphi_p=\psi$ is an isometry. So $\varphi$ is a local isometry, in particular an open map, and it is injective.

**$\varphi$ is surjective.** $\varphi(M)$ is open and nonempty, and $\widetilde M$ is connected; we show that $\varphi(M)$ is closed. Let $y$ be a limit point of $\varphi(M)$. Let $W$ be a uniformly normal neighborhood of $y$, with $\delta\gt 0$ such that for each $q\in W$ there is a geodesic ball $B_\delta(q)\supseteq W$. Choose $x\in M$ with $\varphi(x)\in W$. Let $x_i=\varphi_i^{-1}(\varphi(x))$. Then $d_g(x_i,x)=d_{\widetilde g}(\varphi(x),\varphi_i(x))\to0$, so $x_i\to x$.

Let $w\in T_{\varphi(x)}\widetilde M$ with $\exp_{\varphi(x)}w=y$, $|w|\lt \delta$, and $v_i=(d(\varphi_i)_ {x_i})^{-1}w\in T_{x_i}M$, $|v_i|=|w|$. As $\varphi_i$ is an isometry, $\varphi_i(\exp_{x_i}v_i)=\exp_{\varphi(x)}w=y$. The vectors $v_i$ are bounded and $x_i\to x$, so after passing to a subsequence $(x_i,v_i)\to(x,v)$ in $TM$, $|v|=|w|\lt \delta$. *$\exp_xv$ is defined:* for large $i$, $\varphi_i(x)\in W$, so $\exp$ is defined on the ball of radius $\delta$ in $T_{\varphi_i(x)}\widetilde M$, and by the isometry $\varphi_i^{-1}$ on the ball of radius $\delta$ in $T_xM$. By continuity of $\exp$ on its open domain, $z_i=\exp_{x_i}v_i\to z=\exp_xv$. Then

```math
d_{\widetilde g}(\varphi(z),y)=\lim_id_{\widetilde g}(\varphi_i(z),\varphi_i(z_i))=\lim_id_g(z,z_i)=0 .
```

So $y=\varphi(z)\in\varphi(M)$.

So $\varphi$ is a bijective local isometry, i.e. a Riemannian isometry. $\blacksquare$
