# GTM176 · Problem 5-17

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

By Theorem 5.25 there is a tubular neighborhood $U=E(V)$, where $V=\lbrace (x,v)\in NP:|v|\lt \delta(x)\rbrace$ with a positive continuous $\delta$, and $E|_ V$ is a diffeomorphism.

**A smooth $\delta$.** For each $x\in P$ there is a neighborhood $W_x$ in $P$ on which $\delta\gt \frac12\delta(x)=:c_x$. Let $\lbrace \psi_\alpha\rbrace$ be a smooth partition of unity on $P$ subordinate to the cover $\lbrace W_x\rbrace$, $\mathop{\mathrm{supp}}\psi_\alpha\subseteq W_{x_\alpha}$, and $\delta_1=\sum_\alpha\psi_\alpha c_{x_\alpha}$. It is smooth and positive. At $y\in P$ every $\alpha$ with $\psi_\alpha(y)\gt 0$ has $c_{x_\alpha}\lt \delta(y)$, so $\delta_1(y)\lt \delta(y)$.

Let $V_1=\lbrace (x,v)\in NP:|v|\lt \delta_1(x)\rbrace \subseteq V$. $U_1=E(V_1)$ is a tubular neighborhood of $P$.

**A diffeomorphism $NP\to V_1$.** Define $\Phi:NP\to V_1$, $\Phi(x,v)=\Big(x,\dfrac{\delta_1(x)\thinspace v}{\sqrt{1+|v|^2}}\Big)$. It is smooth, and its inverse is $(x,w)\mapsto\Big(x,\dfrac{w}{\sqrt{\delta_1(x)^2-|w|^2}}\Big)$, also smooth on $V_1$. $\Phi$ fixes the zero section.

So $E\circ\Phi:NP\to U_1$ is a diffeomorphism, and it takes the zero section to $E(x,0)=x$, i.e. to $P$. $\blacksquare$
