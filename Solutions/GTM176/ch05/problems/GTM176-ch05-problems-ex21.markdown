# GTM176 · Problem 5-21

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Let $U$ be a normal neighborhood of $p$. For $x=\exp_p(v)\in U$ let $E_i|_ x$ be the parallel transport of $b_i$ along the radial geodesic $\gamma_v(t)=\exp_p(tv)$, $0\le t\le1$.

*Smooth:* in normal coordinates the transport is the value at $t=1$ of the solution of the linear system $\dot V^k=-v^i\Gamma^k_{ij}(tv)V^j$, $V(0)=b_i$, whose coefficients depend smoothly on the parameter $v$. So $E_i$ is smooth on $U$. *Orthonormal:* parallel transport for the Levi-Civita connection preserves scalar products. $E_i|_ p=b_i$.

*$(\nabla E_i)_ p=0$:* for $w\in T_pM$ small, $E_i$ is parallel along $\gamma_w$, so $\nabla_wE_i=D_t(E_i\circ\gamma_w)(0)=0$. By linearity in $w$ this holds for all $w\in T_pM$. $\blacksquare$
