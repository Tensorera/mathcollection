# GTM176 · Problem 6-31

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $\dim P\lt \dim M$

Let $r:U\to[0,\varepsilon)$ be the radial distance function of $P$. By Theorem 6.40, $r(x)=d_g(x,P)$ on $U$.

**(a)** $r^2$ is smooth on $U$, and on $U\setminus P$, $r$ is smooth with $\mathop{\mathrm{grad}}r=\partial_r\neq0$. So $\delta$ is a regular value of $r$ on $U\setminus P$ and $\delta^2$ is a regular value of $r^2$ on $U$. $P_\delta=(r^2)^{-1}(\delta^2)$ is an embedded hypersurface and $U_\delta=(r^2)^{-1}((-\infty,\delta^2])$ is a regular domain. *Compactness:* $U=E(\lbrace (x,v)\in NP:|v|\lt \varepsilon\rbrace )$, $U_\delta=E(\lbrace |v|\le\delta\rbrace )$ and $P_\delta=E(\lbrace |v|=\delta\rbrace )$, where $E$ is a diffeomorphism on $\lbrace |v|\lt \varepsilon\rbrace$ and $r(E(x,v))=|v|$. The sets $\lbrace |v|\le\delta\rbrace$, $\lbrace |v|=\delta\rbrace$ in the normal bundle of the compact $P$ are compact.

**(b)** Let $S=\lbrace (x,\nu)\in NP:|\nu|=1\rbrace$, the unit normal bundle, a compact manifold of dimension $n-1$, and $\Psi:(0,\varepsilon)\times S\to U\setminus P$, $\Psi(r,(x,\nu))=\exp_x(r\nu)$, a diffeomorphism. $\Psi_\ast (\partial/\partial r)=\partial_r$, and by the Gauss lemma for submanifolds (Theorem 6.38) $\partial_r$ is a unit vector orthogonal to the level sets $P_r=\Psi(\lbrace r\rbrace \times S)$. So $\Psi^\ast g=dr^2+g_r$, with $g_r$ the pullback to $S$ of the induced metric of $P_r$. The densities satisfy $\mu_{\Psi^\ast g}=dr\thinspace \mu_{g_r}$ and $\int_S\mu_{g_r}=\mathop{\mathrm{Area}}(P_r)$. $P$ has measure zero in $M$, as $\dim P\lt n$. By Fubini's theorem $\mathop{\mathrm{Vol}}(U_\delta)=\int_0^\delta\mathop{\mathrm{Area}}(P_r)dr$. $\blacksquare$
