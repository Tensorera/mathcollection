# 16.2.5. Theorem.

**Label:** 16.2.5. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L65)

**Status:** Solved

Put $Z_i=\zeta_iG$ and $A_i=AZ_i$. These are subgroups since $Z_i$ is normal, and they increase from $A$ to $G$. For each $i$, the quotient $A_{i+1}/Z_i$ is the product of $A_i/Z_i$ with the central subgroup $Z_{i+1}/Z_i$. Thus $A_i/Z_i$ is normal in $A_{i+1}/Z_i$ and the quotient by it is abelian. Consequently $A_i\trianglelefteq A_{i+1}$ and $A_{i+1}/A_i$ is abelian.

If $A<G$, choose $i$ with $A_i<G=A_{i+1}$. Then $G'\le A_i$ and $AG'\le A_i<G$, contradicting $AG'=G$. Hence $A=G$.

For $x\in G'$, if a subset $S$ together with $x$ generates $G$, then $\langle S\rangle G'=G$. The preceding result yields $\langle S\rangle=G$. Thus every element of $G'$ is a nongenerator, giving $G'\le\Phi(G)$ by the Frattini characterization.
