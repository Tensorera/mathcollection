# 17.3.2. Theorem (A. I. Mal'cev). (ii) Arbitrary rank.

**Label:** 17.3.2. Theorem (A. I. Mal'cev). (ii) Arbitrary rank.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss03-torsion-free-nilpotent-groups.tex#L100)

**Status:** Solved

For every finitely generated subgroup $F\le G$ choose a divisible closure $D_F$, available from the finitely generated case. If $F\le K$, the radical of $F$ in $D_K$ is a divisible closure of $F$. The uniqueness argument gives an embedding $j_{FK}:D_F\to D_K$ fixing $F$. It is unique because every element of $D_F$ has a positive power in $F$, whose root in $D_K$ is unique. Consequently $j_{KL}j_{FK}=j_{FL}$ whenever $F\le K\le L$, using ordinary function composition.

Represent elements by symbols $(g,m)$ for $g\in G$, $m>0$, identified by $(g,m)\sim(h,n)$ when $g^n=h^m$. In any $D_F$ containing the radicands these symbols mean their unique roots, and formula (10) identifies exactly the equal roots. The embeddings just constructed preserve these interpretations.

To multiply two classes choose a finitely generated subgroup containing both radicands and multiply the corresponding roots in its closure. The product has a positive power in that subgroup, so it determines another symbol. Different choices of representatives and subgroups give the same class by embedding all the finitely many radicands involved into the closure of their generated subgroup. The same common-subgroup argument verifies associativity. The identity is $(1,1)$ and the inverse of $(g,m)$ is $(g^{-1},m)$. The rule $g\mapsto(g,1)$ embeds $G$.

Every element $(g,m)$ has a $k$th root $(g,mk)$. Torsion-freeness follows within a finite-stage closure. If $G$ has class $s$, every finite-stage closure has class at most $s$, so every commutator of weight $s+1$ vanishes by computing it in a common stage. The resulting group contains $G$ and hence has class exactly $s$. Finally any divisible subgroup containing $G$ contains every symbol by uniqueness of roots. Thus the constructed group is a divisible closure.
