# Unnumbered extension, Chapter II §4, line 54

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s04-isomorphisms-the-fundamental-theorem-and-related-topics.tex#L14-L54) · [Annihilator duality](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s03-dual-spaces-and-homogeneous-coordinates.tex#L8)

**Status:** Solved

An order isomorphism preserves joins, intersections and chain lengths. Thus the vector dimensions agree, say $n+1$ with $n\ge2$. First take two left spaces. Choose a basis $e_0,\ldots,e_n$ and choose representatives $f_i$ of the image coordinate points. These form a basis since their points span. Fix $f_0$ and rescale each $f_i$ for $i>0$ so that $\langle e_0+e_i\rangle$ maps to $\langle f_0+f_i\rangle$. Both coefficients in its original image are nonzero, so this is possible.

On each plane spanned by $e_0,e_i,e_j$ for distinct positive $i,j$, Theorem 2.8 supplies a semilinear bijection to its image. Its basis images are $c_k f_k$ for the three indices, and the two normalized sums force $c_0=c_i=c_j=c$. Multiplying all image vectors on the left by $c^{-1}$ preserves their points and conjugates the companion isomorphism, giving a representative carrying each $e_k$ to $f_k$. Its companion is determined by the images of $\langle e_0+t e_i\rangle$. Thus two planes sharing such an axis give the same companion. Any two index pairs are connected by pairs sharing an index, so all yield one $\sigma:K\to F$.

For $P=\langle e_0+\sum_{i>0}x_i e_i\rangle$, join $P$ to the span of all $e_j$ with $j\ne0,i$ and intersect with the $0,i$ axis. The result is $\langle e_0+x_i e_i\rangle$. Applying the isomorphism shows that the normalized image of $P$ has every coordinate $\sigma(x_i)$. Each point at infinity is the intersection of that hyperplane with a line through $\langle e_0\rangle$ and a second affine point, so the same semilinear map gives its image too. Subspaces are joins of their points, completing the proof and its automorphism case.

A right space over $F$ is left over $F^{\mathrm{op}}$, so opposite handedness replaces the field isomorphism by an anti-isomorphism. For an order reversal compose with annihilation on the target, apply the just-proved result and undo annihilation. This switches handedness once and gives both correlation factorizations by using the target or source dual respectively.
