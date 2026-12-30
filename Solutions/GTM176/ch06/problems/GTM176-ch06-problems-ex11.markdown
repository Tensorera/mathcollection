# GTM176 · Problem 6-11

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** An admissible curve in $P$ from $p$ to $q$ is an admissible curve in $M$ with the same length. So the infimum defining $d_g(p,q)$ is over a larger set, and $d_g(p,q)\le d_{\widehat g}(p,q)$.

**(b)** Let $(p_i)$ be a Cauchy sequence for $d_{\widehat g}$. By (a) it is Cauchy for $d_g$, so it converges in $M$ to some $p$, and $p\in P$ since $P$ is closed. $P$ is embedded, so its manifold topology, which is the topology of $d_{\widehat g}$, is the subspace topology. So $p_i\to p$ in $(P,d_{\widehat g})$.

**(c)** Let $M=\mathbb R^2$ and let $P$ be the image of $\gamma(\theta)=(1+e^{-\theta})(\cos\theta,\sin\theta)$, $\theta\in\mathbb R$. $\gamma$ is an injective immersion ($|\gamma'|^2=(1+e^{-\theta})^2+e^{-2\theta}\ge1$; the radius $1+e^{-\theta}$ is strictly monotone). It is an embedding, because $\theta=-\log(|x|-1)$ is a continuous inverse on $P$. $|\gamma'|\ge1$, so both ends have infinite length, and by Problem 6-1 $P$ is isometric to $\mathbb R$; so it is complete. But $P$ is not closed: every point of the unit circle is a limit point. $\blacksquare$
