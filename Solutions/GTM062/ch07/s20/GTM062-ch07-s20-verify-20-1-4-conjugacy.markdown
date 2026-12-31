# 20.1.4. Theorem (Carter). Conjugacy.

**Label:** 20.1.4. Theorem (Carter). Conjugacy.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L78)

**Status:** Solved

Let $K_1,K_2$ be Carter subgroups of $G$ and put $L_i=K_iA$, where $A$ is elementary abelian of order a power of $p$. The quotient argument makes $L_i/A$ Carter subgroups of $G/A$. Induction gives a conjugating element in $G/A$. Lift it and conjugate one $K_i$ so that $L_1=L_2=L$.

For each $i$, let $Q_i$ be the Hall $p'$-subgroup of the finite nilpotent group $K_i$. It is normal there and remains a Hall $p'$-subgroup of $L$ because $[L:K_i]$ is a power of $p$. Thus $K_i\le N_L(Q_i)$. The direct-product calculation for the existence proof applies to $L/A$ nilpotent and shows $N_L(Q_i)$ is nilpotent. If $K_i$ were proper in that group, the normalizer condition for nilpotent groups would give $K_i<N_{N_L(Q_i)}(K_i)\le N_G(K_i)=K_i$, impossible. Hence $K_i=N_L(Q_i)$.

Hall conjugacy in $L$ gives $h\in L$ with $Q_1^h=Q_2$. Therefore $K_1^h=N_L(Q_1)^h=N_L(Q_2)=K_2$. Undoing the preliminary conjugation proves the theorem. The final occurrence of $KA_1$ in the source denotes the common group $K_1A=K_2A$.
