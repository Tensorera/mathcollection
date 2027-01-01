# 16.3.2. Theorem (P. Hall). The induction on Ψ_i.

**Label:** 16.3.2. Theorem (P. Hall). The induction on Ψ_i.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L94)

**Status:** Solved

Let $\Psi=C_\Phi(G_1)$, $\Psi_1=\Psi$ and $\Psi_{i+1}=[\Psi_i,\Phi]$. For $\psi\in\Psi$ define $d_\psi(g)=g^{-1}g^\psi$. This belongs to $G_1$ by the stabilizer condition. Since every member of $\Psi$ fixes $G_1$ pointwise,

$$d_{\psi\eta}(g)=d_\eta(g)d_\psi(g)\qquad(\psi,\eta\in\Psi).$$

In particular $d_{\psi^{-1}}(g)=d_\psi(g)^{-1}$. Also $d_\psi(gu)=u^{-1}d_\psi(g)u$ for $u\in G_1$.

We prove $d_\psi(g)\in G_i$ for $\psi\in\Psi_i$. The initial case holds. Assume it at $i$, take $\psi\in\Psi_i$, $\phi\in\Phi$, and write $g^{\phi^{-1}}=gu$ with $u\in G_1$. Put $d=d_\psi(g)$. Because $\psi$ fixes $G_1$ pointwise, $d$ centralizes $G_1$ whenever $g$ normalizes $G_1$, but this extra condition is unnecessary. Instead, $u^\phi=(g^\phi)^{-1}g\in G_1$ and the stabilizer property on $G_i$ gives $d^\phi\in dG_{i+1}$. To avoid any assumption about conjugation of $G_{i+1}$ by $u$, use the commutator calculation in the next paragraph.

In the semidirect product, Witt's identity for $\psi,\phi,g$ is $[\psi,\phi^{-1},g]^\phi[\phi,g^{-1},\psi]^g[g,\psi^{-1},\phi]^\psi=1$. The middle factor is the identity because $[\phi,g^{-1}]\in G_1$ and $\psi$ centralizes $G_1$. The final factor belongs to $G_{i+1}$ by the inductive hypothesis and $[G_i,\Phi]\le G_{i+1}$, with conjugation by $\psi$ preserving that subgroup. Thus the first factor belongs to $G_{i+1}$ and invariance under $\phi^{-1}$ gives $[\psi,\phi^{-1},g]\in G_{i+1}$.

It follows that the displacement of each generating commutator of $\Psi_{i+1}$ lies in $G_{i+1}$. The product and inverse rules for $d$ extend the conclusion to every element of $\Psi_{i+1}$. This proves the induction without assuming normality of the original series in $G$.
