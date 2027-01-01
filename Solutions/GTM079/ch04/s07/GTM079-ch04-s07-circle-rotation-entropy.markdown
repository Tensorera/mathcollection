# §4.7 (2), Theorem 4.24

**Label:** §4.7 (2), Theorem 4.24

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L8-L20)

If $a$ has finite order, $T^p=I$ for some $p>0$, and the periodic case gives zero entropy.

Suppose $a$ has infinite order. The negative powers are dense in the circle: the closure of the nonnegative powers of $a^{-1}$ is a compact subsemigroup containing inverses, since some positive powers tend to the identity by compactness and subtraction of close exponents. It is thus a closed subgroup containing the infinite cyclic subgroup, whose closure is the full circle because proper closed subgroups of the circle are finite.

For the half-circle partition in the source, the preimages give oriented half-circles with dense starting points. They separate points: for any distinct pair there is an open range of starting points placing one strictly inside and the other strictly outside a half-circle. The map recording their countably many membership indicators is therefore a Borel injection into Cantor space. The standard Borel injection theorem gives a measurable inverse on its image, so these sets generate the Borel sigma-algebra. This is a one-sided generator for an invertible transformation. Corollary 4.18.1 gives $h(T)=0$.

There is also a direct entropy bound. A partition into $r$ half-open arcs has an $n$-block refinement cut by at most $nr$ endpoints, and hence entropy at most $\log(nr)$. Such partitions refine every finite algebra of finite unions of arcs, a generating algebra. Theorem 4.21 gives zero entropy for every rotation from this bound alone.
