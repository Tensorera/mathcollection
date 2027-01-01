# §3. Mayer–Vietoris with arbitrary coefficients

**Label:** §3. Mayer–Vietoris with arbitrary coefficients

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s03-definition-and-basic-properties-of-homology-with-arbitrary-coefficients.tex#L202-L208)

Suppose $X=\operatorname{int}A\cup\operatorname{int}B$, set $D=A\cap B$ and $S=C(A)+C(B)$. In each degree the integral sequence $0\to C(D)\to C(A)\oplus C(B)\to S\to0$ uses the diagonal map and $(a,b)\mapsto a-b$. It is exact because the two cube subgroups intersect in precisely $C(D)$ and their sum is $S$. Since $S$ is free in every degree, the sequence is degreewise split. Tensoring with $G$ preserves exactness by Lemma 3.1.

The associated homology sequence has middle terms $H_n(A;G)\oplus H_n(B;G)$ and $H_n(S\otimes G)$. The small-chain theorem identifies the latter naturally with $H_n(X;G)$. A cycle represented by $a-b$ has $\partial a=\partial b$ in $D$, and its connecting image is $[\partial a]$. This yields the exact Mayer–Vietoris sequence with the source's diagonal and difference signs. Maps preserving the two sets commute with all these constructions, proving naturality.
