# 16.4.7(1)(c) (derivation of (16.4.19))

**Label:** 16.4.7(1)(c) (derivation of (16.4.19))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L341)

Put $r=2-\varepsilon$, $a=\alpha>2$, $b_n=\psi_m(n)$ and $K(x)=\sum_nb_ne^{inx}$. Set $B=\max(1,V_r(b)^r)$. The decay in (16.4.17) implies the weaker estimate $|b_n|\leq C(1+|n|)^{-1/a}$. For an integer $h\geq1$, splitting the integers into residue classes modulo $h$ gives $\sum_n|b_{n+h}-b_n|^r\leq hB$.

For $R\geq h$, the terms with either endpoint of absolute value at most $R$ contribute at most $CR^{1-2/a}$ to $\sum_n|b_{n+h}-b_n|^2$, by the decay bound and summing the squares. On the remaining terms $|b_{n+h}-b_n|^{2-r}\leq CR^{-(2-r)/a}$, so their contribution is at most $ChBR^{-(2-r)/a}$. Choose $R=(hB)^{a/(a-r)}\geq h$. Both bounds are at most $C(hB)^\theta$ with $\theta=(a-2)/(a-r)<1$.

Plancherel now gives $\|(e^{-ihx}-1)K\|_2\leq C(hB)^{\theta/2}$. On $2^{-j-1}\leq|x|\leq2^{-j}$ take $h=2^j$. The factor $|e^{-ihx}-1|$ is bounded below by a positive constant, so Cauchy–Schwarz bounds the integral of $|K|$ there by $CB^{\theta/2}2^{-j(1-\theta)/2}$. The remaining region $1\leq|x|\leq\pi$ uses $h=1$. Summing yields $\|K\|_1\leq CB^{\theta/2}$. Since $B\leq C'2^{(\beta-r)m}$ by (16.4.18), Young's inequality yields (16.4.19) with exponent $(\beta-2+\varepsilon)(\alpha-2)/(2(\alpha-2+\varepsilon))$.
