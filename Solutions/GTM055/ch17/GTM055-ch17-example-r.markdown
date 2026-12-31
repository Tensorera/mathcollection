# Chapter 17 · Example R.

**Label:** Example R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1255-L1307)

**Status:** Solved

Let $f$ be one on $U$ and zero on $V$. It is locally constant and analytic. Put $P=f(T)$. Since $f^2=f$, multiplicativity gives $P^2=P$. Spectral mapping gives $\sigma(P)=\{0,1\}$ because both compact spectral pieces are nonempty. Thus $P$ is neither zero nor identity. Its range $M=\ker(I-P)$ and $N=\ker P$ are closed, nonzero and proper. Every $x$ has the unique splitting $Px+(I-P)x$, since the two kernels intersect trivially.

If $ST=TS$, Proposition 17.23 gives $SP=PS$, hence $S(M)\subset M$ and $S(N)\subset N$. Both spaces are hyperinvariant. In particular $T$ restricts to bounded operators $A$ and $B$ on them. For $\alpha$ outside both restricted spectra, the bounded operator

$$S=(\alpha I_M-A)^{-1}P+(\alpha I_N-B)^{-1}(I-P)$$

is the inverse of $\alpha I-T$, as multiplication on each summand shows. Its norm is bounded by the sum of the two inverse norms multiplied by the corresponding projection norms. Thus $\sigma(T)\subset\sigma(A)\cup\sigma(B)$.

For $\alpha\notin K$, let $g$ equal $1/(\alpha-z)$ on $U\setminus\{\alpha\}$ and zero on $V$. This is analytic on a neighborhood of $\sigma(T)$, and $(\alpha-z)g=f$, $fg=g$. Consequently $G=g(T)$ satisfies $(\alpha I-T)G=G(\alpha I-T)=P$ and $PG=GP=G$. Restriction to $M$ gives an inverse for $\alpha I_M-A$. Therefore $\sigma(A)\subset K$. Interchanging the pieces and using $1-f$ gives $\sigma(B)\subset L$. Since $K\cup L=\sigma(T)$ and the pieces are disjoint, both inclusions are equalities.
