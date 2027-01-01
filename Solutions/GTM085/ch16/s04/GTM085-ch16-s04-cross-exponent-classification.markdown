# 16.4.3 Remark (2)

**Label:** 16.4.3 Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L126)

If $q\leq2\leq p$, normalized measure inclusions and Plancherel give $\|U_\phi f\|_q\leq\|\phi\|_\infty\|f\|_p$ for every bounded symbol. Character testing gives the reverse norm bound, so $(p,q)=\ell^\infty$ isometrically and $\mathfrak m(p,q)=P$.

Suppose now $q>2$. For $N=2^j$, Rudin–Shapiro polynomials $P_N$ have coefficients $\pm1$ on $0,\ldots,N-1$ and $\|P_N\|_\infty\leq\sqrt{2N}$. This follows from the recursion $P_{2N}=P_N+e_NQ_N$, $Q_{2N}=P_N-e_NQ_N$, starting with $P_1=Q_1=1$, whose squared moduli sum to $2N$ at length $N$. Place copies of these coefficient blocks on disjoint frequency intervals and define a single bounded sign symbol equal to their coefficients there. Applied to the correspondingly modulated $P_N$, it produces a modulated $\sum_{n=0}^{N-1}e_n$, whose $L^q$ norm is at least $c_qN^{1-1/q}$ by integration over $|x|\leq1/N$, also valid for $q=\infty$. The input $L^p$ norm is at most $\sqrt{2N}$, so the operator is unbounded for every $p$ when $q>2$.

If $p<2$, apply the preceding argument to $(q',p')$, whose target exponent exceeds two, and invoke duality. This covers precisely the complement of $q\leq2\leq p$ and proves strictness in both formulations.
