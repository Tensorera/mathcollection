# Chapter IV, Lemma 7.6 — Avoiding the singular locus

**Label:** Lemma 7.6, choice of coordinates

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s07-bezout-s-theorem.tex#L106) · [Notation 7.4](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s07-bezout-s-theorem.tex#L70)

**Status:** Solved

Let $r=\dim V$, $s=\dim W$, and write the reduced transform $V'$ as the union of the $\deg V$ projective $r$-planes $S_i$ obtained in Lemma 7.3. Their pairwise intersections have dimension at most $r-1$. The singular locus $E$ of the reduced pure-dimensional variety $W$ has dimension at most $s-1$.

Choose a general relative position of $W$ and the auxiliary plane $L$ of dimension $2n-r-s$. For a fixed $S_i$, a general intersection $S_i\cap L$ has dimension $n-s$. General such complementary planes meet $W$ in $\deg W$ distinct points. They avoid $E$, since $(n-s)+(s-1)<n$. The same incidence estimate shows that a general triple intersection $(S_i\cap S_j)\cap W\cap L$ is empty, since its expected dimension is at most $(r-1)+s+(2n-r-s)-2n=-1$.

For precision, these general-position assertions follow by varying independent projective transformations of $W,L$. For a fixed point of the first variety, requiring its membership in the two transformed varieties imposes their two codimensions on the transformation parameters, by transitivity and the stabilizer dimension formula. A negative expected dimension therefore gives a proper exceptional image. There are finitely many planes and pairs, so the good open conditions hold simultaneously. The resulting $\deg V\deg W$ points are all distinct and nonsingular on $W$. One may absorb the chosen transformations into the initial coordinate descriptions of $W,L$, making their parameter matrices the identities as in the proof. Merely relabeling all objects by a common coordinate change would not remove singular incidences.
