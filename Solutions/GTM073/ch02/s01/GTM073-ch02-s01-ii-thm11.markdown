# Theorem 1.1.

**Label:** Theorem 1.1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-free-abelian-groups.tex#L35-L60)

(i) implies (ii). For a basis $X$, every $x\in X$ has infinite order by independence. The cyclic groups $\langle x\rangle$ generate $F$, and any finite relation among elements of distinct such groups has all its terms zero by independence. Hence their sum is internal and direct.

(ii) implies (iii). Choose a generator of each cyclic summand. The map sending a finitely supported tuple of integers to the corresponding sum of multiples of these generators is surjective by generation and injective by directness.

(iii) implies (iv). Transport the coordinate vectors $e_x$ of $\bigoplus_X\mathbf Z$ to $F$ by the given isomorphism, writing their images as $\iota(x)$. For a function $f:X\to A$ into an abelian group, put $h(\sum n_x\iota(x))=\sum n_xf(x)$. The coordinates are unique and finitely supported, so this defines a function. Coordinatewise addition and commutativity in $A$ give additivity. Its values on the generators force uniqueness.

(iv) implies (i). Put $D=\bigoplus_X\mathbf Z$. The universal property gives $u:F\to D$ with $u\iota(x)=e_x$. Define $v:D\to F$ by $v((n_x))=\sum n_x\iota(x)$. Then $uv$ fixes every coordinate vector, hence is the identity. Both $vu$ and the identity of $F$ extend $\iota$, so uniqueness gives $vu=1_F$. Thus $\iota(X)$ is the image of a basis under an isomorphism.

The nonempty convention requires nonempty indexing families in (ii) and (iii) as well. Allowing empty bases and empty sums extends all four versions to the trivial group.
