# GTM176 · Problem 6-26

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $S$ is nonempty

**(a)** Let $r=d_g(p,S)$ and choose $s_i\in S$ with $d_g(p,s_i)\to r$. The sequence is bounded and $M$ is complete, so after passing to a subsequence $s_i\to s$, and $s\in S$ because $S$ is closed. $d_g(p,s)=r$. By Hopf–Rinow there is a minimizing geodesic segment from $p$ to $s$; its length is $r$.

**(b)** Let $\gamma:[0,r]\to M$ be unit-speed from $p$ to $s\in S$ with $L(\gamma)=d_g(p,S)$. Let $w\in T_sS$. Choose a smooth curve $\alpha:(-\varepsilon,\varepsilon)\to S$ with $\alpha(0)=s$, $\alpha'(0)=w$, and a variation $\Gamma$ of $\gamma$ with $\Gamma(\sigma,0)=p$, $\Gamma(\sigma,r)=\alpha(\sigma)$ (e.g. using a variation field $V$ along $\gamma$ with $V(0)=0$, $V(r)=w$ and correcting the end in coordinates near $s$). $L(\Gamma_\sigma)\ge d_g(p,S)=L(\Gamma_0)$, so by the first variation formula $0=\frac d{d\sigma}|_ 0L(\Gamma_\sigma)=\langle V(r),\gamma'(r)\rangle=\langle w,\gamma'(r)\rangle$ ($\gamma$ is a geodesic). So $\gamma'(r)\perp T_sS$.

**(c)** $M=\mathbb R$, $S=(0,1)$, $p=-1$. $d(p,S)=1$, but no point of $S$ is at the distance $1$ from $p$. $\blacksquare$
