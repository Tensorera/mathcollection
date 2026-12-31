# Remark. The proof is left to the reader.

**Label:** Remark. The proof is left to the reader.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch09-s31-central-asymptotic-problem.tex#L398-L519)

**Status:** Solved

Write $Z_k=X_{nk}$, suppressing the row index, $a_k=E[Z_k1_{|Z_k|<\epsilon}]$, $W_k=Z_k-a_k$, and $f_k(u)=Ee^{iuZ_k}$. Uniform asymptotic negligibility gives $\max|a_k|\to0$. The accompanying law has characteristic function $\exp(iua_k+Ee^{iuW_k}-1)$.

Tightness of either family of sums gives a $d>0$ on which its characteristic functions have modulus at least $1/2$, uniformly in the row. Indeed split the expectation of $|e^{iuS}-1|$ at a common compact interval. For the original sums independence and $1-x\le-\log x$ give $\sum(1-|f_k(u)|^2)\le2\log2$ there. For the accompanying sums one has $\sum E(1-\cos(uW_k))\le\log2$ there.

Integrating over $[-d,d]$ uses $1-\sin(dx)/(dx)\ge C_d\min(x^2,1)$, by its positive quadratic limit at zero, positivity elsewhere and limit one at infinity. Thus in the first case $\sum E\min((Z_k-Z'_k)^2,1)$ is bounded for independent copies $Z'_k$, and in the second $\sum E\min(W_k^2,1)$ is bounded. The latter implies the former by the triangle inequality and truncation.

For fixed $c>0$, eventually $P(|Z'_k|<c/2)\ge1/2$ uniformly. On this event and $|Z_k|\ge c$ the difference has magnitude at least $c/2$. Independence gives (i), absorbing finitely many early rows. Put $V_k=Z_k1_{|Z_k|<\epsilon}$. On the event that both copies are small, $(V_k-V'_k)^2\le\max(1,4\epsilon^2)\min((Z_k-Z'_k)^2,1)$. On its complement the square is at most $4\epsilon^2$ and the probability at most $2P(|Z_k|\ge\epsilon)$. Summing and using $2\operatorname{Var}V_k=E(V_k-V'_k)^2$ gives (ii).

Finally $\gamma_k=Ee^{iuW_k}-1$ tends to zero uniformly in $k$. On the small set expand to first order, bounding the quadratic remainder by $u^2 E[(Z_k-a_k)^2 1_{|Z_k|<\epsilon}]/2$. The uncancelled linear expectation is $a_kP(|Z_k|\ge\epsilon)$, and the large-set contribution is at most twice that probability. Thus $\sum|\gamma_k|$ is bounded and $\sum|\gamma_k|^2\to0$. Telescoping the products and using $|e^z-1-z|\le e^{|z|}|z|^2/2$ proves characteristic-function equivalence, hence the same subsequential weak limits by tightness and the continuity theorem. This proof uses deterministic factors under independence. The random maximum in the preceding general proof cannot in general be taken outside an expectation as displayed there.
