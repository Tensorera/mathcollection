# GTM176 · Problem 2-6

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $\pi:\widetilde M\to M$ and $G$ be as in the theorem: each $\varphi\in G$ is an isometry with $\pi\circ\varphi=\pi$, and for $p_1,p_2$ in the same fiber there is $\varphi\in G$ with $\varphi(p_1)=p_2$.

**Uniqueness.** If $\pi$ is a Riemannian submersion for $g$, then for $y\in M$, $x\in\pi^{-1}(y)$ and $v,w\in T_yM$: $g_y(v,w)=\widetilde g_x(\widetilde v,\widetilde w)$, where $\widetilde v,\widetilde w\in H_x$ are the horizontal vectors with $d\pi_x\widetilde v=v$, $d\pi_x\widetilde w=w$. So $g$ is determined.

**Existence.** Define $g_y$ by this formula. *Independence of $x$:* let $x_1,x_2\in\pi^{-1}(y)$ and $\varphi(x_1)=x_2$, $\varphi\in G$. From $\pi\circ\varphi=\pi$, $d\pi_{x_2}\circ d\varphi_{x_1}=d\pi_{x_1}$. So $d\varphi_{x_1}$ takes $V_{x_1}$ to $V_{x_2}$ (isomorphically), and since it is a linear isometry, $H_{x_1}$ to $H_{x_2}$. If $\widetilde v_1\in H_{x_1}$ is the lift of $v$ at $x_1$, then $d\varphi(\widetilde v_1)\in H_{x_2}$ and $d\pi(d\varphi\widetilde v_1)=v$, so it is the lift at $x_2$. Hence $\widetilde g_{x_2}(\widetilde v_2,\widetilde w_2)=\widetilde g_{x_2}(d\varphi\widetilde v_1,d\varphi\widetilde w_1)=\widetilde g_{x_1}(\widetilde v_1,\widetilde w_1)$.

$g_y$ is an inner product, because $v\mapsto\widetilde v$ is a linear isomorphism onto $H_x$. *Smoothness:* near $y_0\in M$ there is a smooth local section $\sigma$ of $\pi$. For smooth vector fields $X,Y$ on $M$, $g(X,Y)=\widetilde g(\widetilde X,\widetilde Y)\circ\sigma$ near $y_0$, and the horizontal lifts are smooth. So $g(X,Y)$ is smooth.

By definition $d\pi_x:H_x\to T_{\pi(x)}M$ is a linear isometry for all $x$, so $\pi$ is a Riemannian submersion. $\blacksquare$
