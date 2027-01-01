# §2.2 — invertibility modulo zero

**Label:** §2.2 — invertibility modulo zero

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s02-isomorphism-of-measure-preserving-transformations.tex#L62)

Suppose $M=X\setminus N$ is conull, $T(M)=M$ and $T|_M$ is invertible measure-preserving. Define $S=T$ on $M$ and $S=I$ on $N$. This is a bijection whose inverse equals $(T|_M)^{-1}$ on $M$ and the identity on $N$. Both maps are measurable by the measurable partition into $M,N$. Their preimages of a measurable set have the required measure because the $N$ piece is null and the restrictions on $M$ preserve measure. The identity on $M$ intertwines $T$ and $S$.

Conversely, let an invertible measure-preserving $S$ agree with $T$ on a conull measurable set $M$. The set $P=\bigcap_{j\in\mathbb Z}S^jM$ is measurable, conull and satisfies $SP=P$. Since $P\subseteq M$, $T|_P=S|_P$. Thus $T(P)=P$ and this restriction is invertible measure-preserving, proving invertibility modulo zero.
