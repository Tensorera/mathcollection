# GTM176 · Problem 2-3

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Define $\Phi:C\times\mathbb S^1\to S_C$ by $\Phi((r,z),(\cos\theta,\sin\theta))=(r\cos\theta,r\sin\theta,z)$. It is the restriction of the diffeomorphism $H\times\mathbb S^1\to\mathbb R^3\setminus\lbrace z\text{-axis}\rbrace$, $((r,z),\omega)\mapsto(r\omega,z)$, with inverse $(x,y,z)\mapsto\big((\rho,z),(x,y)/\rho\big)$, $\rho=\sqrt{x^2+y^2}$. It maps $C\times\mathbb S^1$ onto $S_C$ by the definition of $S_C$. So $\Phi$ is a diffeomorphism between the embedded submanifolds.

Let $\gamma(t)=(a(t),b(t))$ be a local parametrization of $C$ and $\theta$ the angle on $\mathbb S^1$. By Exercise 2.22, $\Phi^\ast \overline g=(a'^2+b'^2)dt^2+a^2d\theta^2$. The first term is the metric of $C$ induced from $H$, $d\theta^2$ is the metric of $\mathbb S^1$, and $a(t)$ is the distance from $\gamma(t)$ to the $z$-axis. So $\Phi^\ast \overline g=g_C\oplus a^2g_{\mathbb S^1}$, the warped product metric. $\blacksquare$
