# 16.3.2. Theorem (P. Hall). Formula (12) and the class bound.

**Label:** 16.3.2. Theorem (P. Hall). Formula (12) and the class bound.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L103)

**Status:** Solved

For any $c,g$ the commutator convention gives $c^g=c[c,g]$. Taking $c=[\psi_i,\phi^{-1}]$ proves (12). The Witt-identity calculation gives $[c,g]\in G_{i+1}$, while $c\in\Psi_{i+1}\le\Psi=C_\Phi(G_1)$. Thus $c$ commutes with every element of $G_{i+1}$.

Write $w$ as a product of the generators $c$ and their inverses. Each conjugated generator equals $c$ times an element of $G_{i+1}$. For an inverse generator use $(c^g)^{-1}=(c[c,g])^{-1}=c^{-1}[c,g]^{-1}$, using the same commutation. In the full conjugated product every $G_{i+1}$ factor can be moved past every $\Psi$ factor. Therefore $w^g\in wG_{i+1}$ and $[w,g]\in G_{i+1}$.

This establishes $[G,\Psi_i]\le G_i$ up to $i=r$. Since $G_r=1$, every element of $\Psi_r$ acts identically on $G$, so $\Psi_r=1$. The restriction argument gives $\gamma_{1+\binom{r-1}{2}}\Phi\le\Psi_1$. Commuting another $r-1$ times with $\Phi$ gives $\gamma_{1+\binom r2}\Phi=1$, proving the bound.
