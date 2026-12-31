# 17.3.1. Theorem. (i) Radical closure and the finite-index criterion.

**Label:** 17.3.1. Theorem. (i) Radical closure and the finite-index criterion.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss03-torsion-free-nilpotent-groups.tex#L22)

**Status:** Solved

Write $R=\sqrt H=\{g\in G:g^m\in H\text{ for some positive integer }m\}$. It contains the identity and is closed under inverses, since $(g^{-1})^m=(g^m)^{-1}$. For $x,y\in R$ choose a common positive multiple $m$ of the two witnessing exponents. Put $A=\langle x,y\rangle$, $B=A\cap H$, and $A_i=\gamma_iA$. Then $x^m,y^m\in B$.

If $[A:B]$ is finite, the sequence of right cosets $B,Bxy,B(xy)^2,\ldots$ repeats. Equality of two such cosets gives $(xy)^k\in B$ for some $k>0$, hence $xy\in R$. This argument does not require $B$ normal.

To see the needed finiteness, each $BA_i$ is a subgroup because $A_i\trianglelefteq A$. The factor $BA_i/BA_{i+1}$ is a quotient of $A_i/A_{i+1}$, since the image of $A_i$ generates the factor. Indeed modulo $A_{i+1}$ the subgroup $A_i/A_{i+1}$ is central, so $BA_{i+1}/A_{i+1}$ is normal in $BA_i/A_{i+1}$. Each factor is therefore finitely generated abelian by Lemma 17.2.1. For each weight-$i$ commutator $w$ on $x,y$, multilinearity modulo $A_{i+1}$ gives $w^{m^i}\equiv w(x^m,y^m)\pmod{A_{i+1}}$, where every entry of the commutator is replaced by its $m$th power. The substituted value belongs to $B$. These commutators generate $A_i/A_{i+1}$, so the factor has exponent dividing $m^i$ and is finite. Multilinearity here follows inductively from the commutator product identities modulo the next lower central term.

Since $A$ is nilpotent, the chain ends at $B$. Multiplying its finitely many finite indices yields $[A:B]<\infty$. The preceding coset argument now proves that $R$ is a subgroup.
