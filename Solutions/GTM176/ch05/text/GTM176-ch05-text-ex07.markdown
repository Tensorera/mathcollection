# GTM176 · Exercise 5.7

- **Statement:** [ch05-s03-metric-connections.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s03-metric-connections.tex)
- **Status:** Solved
- **Statement issue:** in the pseudo-Riemannian case "$\lvert\gamma'(t)\rvert$ is constant" should be read as "$\langle\gamma',\gamma'\rangle$ is constant"; this is equivalent, by continuity of $\langle\gamma',\gamma'\rangle$

By Proposition 5.5(d) with $V=W=\gamma'$, $\dfrac d{dt}\langle\gamma',\gamma'\rangle=2\langle D_t\gamma',\gamma'\rangle$.

**(a)** So $\langle\gamma',\gamma'\rangle$ is constant if and only if $D_t\gamma'\perp\gamma'$ for all $t$. $|\gamma'|=|\langle\gamma',\gamma'\rangle|^{1/2}$ is constant if and only if the continuous function $\langle\gamma',\gamma'\rangle$ has constant absolute value, i.e. is itself constant on the interval $I$.

**(b)** For a geodesic $D_t\gamma'=0$, so (a) applies. $\blacksquare$
