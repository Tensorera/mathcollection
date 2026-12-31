# 17.1.7. Theorem (Frattini).

**Label:** 17.1.7. Theorem (Frattini).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss01-finite-nilpotent-groups.tex#L108)

**Status:** Solved

Let $A=\Phi(G)$ for finite $G$. Automorphisms permute the maximal subgroups, so $A$ is characteristic and in particular normal. Choose a Sylow $p$-subgroup $P$ of $A$. For each $g\in G$, normality makes $P^g$ a Sylow $p$-subgroup of $A$. Sylow conjugacy within $A$ gives $P^g=P^a$ for some $a\in A$, so $ga^{-1}\in N_G(P)$. Hence $G=N_G(P)A=AN_G(P)$.

If $N_G(P)$ were proper, it would be contained in a maximal subgroup $M$ of the finite group $G$. But $A\le M$ as well, contradicting $AN_G(P)=G$. Thus $N_G(P)=G$. Every Sylow subgroup of $A$ is normal in $G$ and consequently in $A$. Burnside–Wielandt now proves that $A$ is nilpotent.

Conversely, a Sylow subgroup normal in $A$ is unique there and hence characteristic in $A$, so it is also normal in $G$. This explains the equivalence used in the source.
