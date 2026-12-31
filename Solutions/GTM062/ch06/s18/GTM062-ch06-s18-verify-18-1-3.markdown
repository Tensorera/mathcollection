# 18.1.3. Theorem (D. H. McLain).

**Label:** 18.1.3. Theorem (D. H. McLain).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s18-ss01-local-nilpotence.tex#L27)

**Status:** Solved

Suppose a maximal proper subgroup $H$ of a locally nilpotent group $G$ is not normal. A subgroup containing $G'$ is normal as the inverse image of a subgroup of the abelianization. Hence choose $x\in G'\setminus H$. Maximality gives $G=\langle H,x\rangle$.

Write $x$ as a finite product of commutators, replacing inverse commutators by commutators with their arguments interchanged. Every entry in this expression is a finite word in $x$ and members of $H$. Collect the finitely many members of $H$ actually used, and let $H^*$ be the subgroup they generate. Put $G^*=\langle H^*,x\rangle$.

Then $G^*$ is finitely generated and therefore nilpotent. The chosen commutator expression gives $x\in(G^*)'$, so $H^*(G^*)'=G^*$. Theorem 16.2.5 implies $H^*=G^*$, contradicting $x\notin H$. Thus every maximal subgroup is normal.
