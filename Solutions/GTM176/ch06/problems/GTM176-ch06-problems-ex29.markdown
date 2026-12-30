# GTM176 · Problem 6-29

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** we may assume $M$ connected; $X$ is then nowhere zero

$X$ is parallel, so $|X|$ is locally constant; on a connected $M$ it is a constant $\ne0$, and we may divide $X$ by it and assume $|X|=1$.

$X^\flat$ is parallel, so by Problem 5-13(a) $dX^\flat=0$. In a simply connected neighborhood $U_1$ of $p$, $X^\flat=df$ for a smooth function $f$, $f(p)=0$, i.e. $X=\mathop{\mathrm{grad}}f$. $\nabla X=0$, so by Problem 5-22 $X$ is a Killing field, and its flow $\theta_t$ consists of isometries. $Xf=|X|^2=1$, so $f(\theta_t(x))=f(x)+t$.

Let $N_0=f^{-1}(0)$, an embedded hypersurface containing $p$ to which $X$ is normal. The map $\Phi(x,t)=\theta_t(x)$ is defined and smooth near $(p,0)\in N_0\times\mathbb R$; $d\Phi_{(p,0)}$ is the identity on $T_pN_0$ and takes $\partial_t$ to $X_p$, so it is invertible. So there are a neighborhood $N$ of $p$ in $N_0$ and an open interval $I\ni0$ such that $\Phi:N\times I\to U$ is a diffeomorphism onto a neighborhood of $p$.

*The metric.* At $(x,t)$: $d\Phi(\partial_t)=X$, a unit vector. For $v\in T_xN$, $d\Phi(v)=d(\theta_t)_ xv$, which is tangent to $f^{-1}(t)$, hence orthogonal to $X$; and $\langle d\Phi v,d\Phi w\rangle=\langle v,w\rangle$ because $\theta_t$ is an isometry. So $\Phi^\ast g=g_N\oplus dt^2$, where $g_N$ is the induced metric on $N$. So $U$ is isometric to $N\times I$. $\blacksquare$
