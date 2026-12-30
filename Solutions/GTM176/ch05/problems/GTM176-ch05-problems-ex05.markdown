# GTM176 · Problem 5-5

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** $\nabla Y=0$ on $\mathbb R^n$ means $\partial_iY^k=0$, so $Y$ has constant components. There is exactly one such field with $Y_p=v$.

**(b)** The metric is $d\varphi^2+\sin^2\varphi\thinspace d\theta^2$; this is Problem 5-4 with $t=\varphi$, $a=\sin\varphi$. So

```math
\nabla_{X_\theta}X_\varphi=\Gamma^\theta_{\theta\varphi}X_\theta=\cot\varphi\,X_\theta,\qquad\nabla_{X_\varphi}X_\varphi=0 .
```

On the equator $\varphi=\frac\pi2$, $\cot\varphi=0$, and the velocity of the equator (parametrized by $\theta$) is $X_\theta$. So $X_\varphi$ is parallel along the equator. The velocity of a meridian parametrized by $\varphi$ is $X_\varphi$, so $X_\varphi$ is parallel along each meridian.

**(c)** $p=(1,0,0)$ is the point $\varphi=\frac\pi2,\theta=0$. Let $W$ be parallel on a neighborhood of $p$, which we may take to be $|\varphi-\frac\pi2|\lt \varepsilon$, $|\theta|\lt \varepsilon$, with $W_p=X_\varphi|_ p$. Along the equator both $W$ and $X_\varphi$ are parallel and agree at $p$, so they agree on the equator. Along each meridian both are parallel and agree at the equator, so $W=X_\varphi$ on the whole neighborhood. But $\nabla_{X_\theta}X_\varphi=\cot\varphi\thinspace X_\theta\neq0$ for $\varphi\neq\frac\pi2$, a contradiction.

**(d)** If $\Phi:U\to V\subseteq\mathbb R^2$ were an isometry from a neighborhood of $p$ onto an open set, let $Y$ be the parallel field on $\mathbb R^2$ with $Y_{\Phi(p)}=d\Phi(X_\varphi|_ p)$, which exists by (a). By naturality of the Levi-Civita connection (Proposition 5.13), $W=(\Phi^{-1})_ \ast Y$ is parallel on $U$ with $W_p=X_\varphi|_ p$, contradicting (c). $\blacksquare$
