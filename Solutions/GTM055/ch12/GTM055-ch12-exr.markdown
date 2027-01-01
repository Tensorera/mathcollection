# Chapter 12 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L239-L259)

**Status:** Solved

Interpret the printed $\ell_x$ as $\ell_\infty$ for bounded weights. Write $F_dx$ for the shift with $(F_dx)_{n+1}=\delta_nx_n$ and $B_dx$ for $(B_dx)_n=\delta_nx_{n+1}$. Put $r_0=1$ and $r_{n+1}/r_n=\delta_n/\delta'_n$. In the unilateral case $r_n=\rho_n$ for $n>0$. Thus $D=M_r$ and $D^{-1}$ are bounded on every indicated space. Direct coordinate substitution gives $D^{-1}F_dD=F_{d'}$ and $DB_dD^{-1}=B_{d'}$.

In the bilateral case solve the same recurrence in both directions from zero. Then $r_n=\rho_{n,0}$ for $n>0$ and $r_n=1/\rho_{-n,n}$ for $n<0$. The bounds again give an invertible diagonal and the same identities.

The phrase “all similar to one another” is false if it includes comparison of opposite directions. Take both sequences equal to $1$ for $n<0$ and $2$ for $n\geq0$. All ratios are one. On bilateral $\ell_2$, $B_d$ has an eigenvector with $x_0=1$ and $x_{n+1}=\lambda x_n/\delta_n$ whenever $1<|\lambda|<2$, since both tails decay geometrically. The forward recurrence $x_{n+1}=\delta_nx_n/\lambda$ grows on the positive tail for these same eigenvalues unless the vector vanishes. Problem Q rules out similarity. The criterion proves similarity separately in each direction.

For $|\gamma|=1$, take $r_n=\gamma^{-n}$ in the forward identity and in the backward identity. They give similarity to $\gamma F_d$ and $\gamma B_d$ respectively, even with zero weights. Spectral invariance under similarity and $\sigma(\gamma S)=\gamma\sigma(S)$ give circular symmetry.
