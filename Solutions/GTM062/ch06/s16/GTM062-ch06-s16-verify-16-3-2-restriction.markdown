# 16.3.2. Theorem (P. Hall). Restriction to G_1.

**Label:** 16.3.2. Theorem (P. Hall). Restriction to G_1.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L74)

**Status:** Solved

When $r=1$, the condition $[G,\Phi]\le G_1=1$ forces every automorphism in $\Phi$ to be the identity. For $r>1$ restriction to $G_1$ is a homomorphism $\Phi\to\operatorname{Aut}(G_1)$ because every member preserves $G_1$. Its kernel is $\Psi=C_\Phi(G_1)$, and its image is contained in the stabilizer of the shorter series $G_1\ge\cdots\ge G_r=1$.

By induction the latter stabilizer has class at most $d=\binom{r-1}{2}$. Its subgroups have the same upper bound on their classes, giving $\gamma_{d+1}(\Phi/\Psi)=1$ and therefore $\gamma_{d+1}\Phi\le\Psi$.

Put $\Psi_1=\Psi$, $\Psi_{i+1}=[\Psi_i,\Phi]$. Normality of $\Psi$ in $\Phi$ and induction imply that all $\Psi_i$ are normal in $\Phi$ and $\Psi_{i+1}\le\Psi_i$. A further induction gives $\gamma_{d+i}\Phi\le\Psi_i$. Thus $\Psi_r=1$ would imply $\gamma_{d+r}\Phi=1$, yielding class at most $d+r-1=\binom r2$.
