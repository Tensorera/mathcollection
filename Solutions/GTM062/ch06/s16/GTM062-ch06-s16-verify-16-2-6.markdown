# 16.2.6. Theorem.

**Label:** 16.2.6. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L77)

**Status:** Solved

Let $A$ be maximal among abelian normal subgroups and put $H=C_G(A)$. Since $A$ is normal, conjugation by $G$ preserves its centralizer, so $H\trianglelefteq G$. Also $A\le H$. Write $Z_i=\zeta_iG$ and induct on $i$ to show $H\cap Z_i\le A$. The case $i=0$ is immediate.

For $x\in H\cap Z_{i+1}$ and $g\in G$, the commutator $[x,g]$ belongs to $H\cap Z_i$ and hence to $A$. Therefore $x^g=x[x,g]\in\langle A,x\rangle$. Together with normality of $A$ this proves that $\langle A,x\rangle$ is normal. It is abelian because $x$ centralizes $A$. Maximality yields $x\in A$. At the final upper central term this gives $H=A$.

Every abelian subgroup containing $A$ centralizes $A$ and therefore equals $A$, proving maximality even without the normality restriction. Conjugation on $A$ defines a homomorphism into $\operatorname{Aut}(A)$ with kernel $C_G(A)=A$. Hence $G/A$ embeds in $\operatorname{Aut}(A)$.
