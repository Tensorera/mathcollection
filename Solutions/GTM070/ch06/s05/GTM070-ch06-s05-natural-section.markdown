# Lemma 5.2. Construction of the natural section ν_n

**Label:** Lemma 5.2. Construction of the natural section ν_n

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L150-L215)

Put $P_j=1-E_jA_j$ and $P=P_1\cdots P_n$. Since $A_jE_j=1$, $P_jE_j=0$. For $i<j$, the coordinate identities give $A_jE_i=E_iA_{j-1}$ and $E_jE_i=E_iE_{j-1}$. Hence $P_jE_i=E_iP_{j-1}$, with the latter operator acting in one lower degree.

In $PE_i$ move $E_i$ past the factors with indices greater than $i$ using that identity. It then meets $P_i$, giving zero. Every degenerate cube lies in an image of some $E_i$, so $P$ kills $D_n(X)$ and factors through the quotient as $P=\nu_n\mu_n$.

Every $P_j$ changes a chain by an element of $D_n(X)$, so $\mu_nP=\mu_n$ and surjectivity of $\mu_n$ gives $\mu_n\nu_n=1$. All faces and degeneracies commute with postcomposition, proving naturality. For $n=0$ the empty product is the identity.

**Source defect.** In the repeated product on line 211 the second factor is printed with $E_1A_2$. The defining product and the annihilation argument use $E_2A_2$.
