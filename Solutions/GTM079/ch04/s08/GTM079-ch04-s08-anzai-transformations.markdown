# §4.8 — Anzai example

**Label:** §4.8 — Anzai example

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s08-how-good-an-invariant-is-entropy.tex#L12-L26) · [Affine entropy formula](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L336-L350)

Write $T_p(z,w)=(az,z^pw)$ for nonzero integer $p$ and $a$ of infinite order. These are affine Haar-preserving automorphisms. Their linear parts have matrices with diagonal entries one and a single off-diagonal entry $p$, so both eigenvalues are one. The toral affine entropy formula gives $h(T_p)=0$ for every such $p$.

**Ergodicity and eigenfunctions.** The characters $e_{r,s}(z,w)=z^rw^s$, indexed by $\mathbb Z^2$, form an orthonormal basis. Direct substitution gives $U_pe_{r,s}=a^re_{r+ps,s}$. For $s=0$ these are $g_r=z^r$ with eigenvalues $a^r$. For $s\ne0$, the index $r$ moves in an infinite arithmetic progression. The eigenvector equation forces constant coefficient modulus along each such progression, since the multipliers and eigenvalue have modulus one. Square summability therefore makes all those coefficients zero. The only eigenfunctions are constant multiples of $g_r$ for the respective eigenvalues, which are distinct. In particular the only fixed functions are constants, proving ergodicity.

**The omitted basis construction.** For each $s\ne0$ choose the representatives $e_{r,s}$ with $0\le r<|ps|$. Every pair of indices with second coordinate $s$ lies in a unique orbit of one of these representatives, and $U_p^j e_{r,s}$ is a unit scalar times $e_{r+jps,s}$ for every integer $j$. There are countably infinitely many representatives as $s$ varies. Enumerate them as $f_i$. Then the family $\{g_n:n\in\mathbb Z\}\cup\{U_p^jf_i:j\in\mathbb Z,i\ge0\}$ is an orthonormal basis. Carry out the same construction for $q$ with representatives $h_i$. Mapping $g_n$ to itself and $U_p^jf_i$ to $U_q^jh_i$ identifies orthonormal bases, hence extends to a unitary. On the first family both operators multiply by $a^n$, and on the second they increment $j$. Thus $WU_p=U_qW$.

**Failure of conjugacy.** A conjugacy would be realized by a point isomorphism on conull domains by Theorem 2.6. Write it $\phi=(f,g)$, so $f\circ T_p=af$ and $g\circ T_p=f^qg$. The eigenfunction calculation gives $f=cz$ with $|c|=1$. Thus $g\circ T_p=c^qz^qg$. Write $g=\sum_{r,s}b_{r,s}e_{r,s}$. Comparing the coefficient at $e_{r+ps,s}$ gives

```math
a^rb_{r,s}=c^qb_{r+ps-q,s}.
```

For $ps\ne q$, equal absolute values along infinitely many indices force $b_{r,s}=0$. Thus $q=pt$ for some integer $t$ is necessary, and only $s=t$ can occur. For that index, a nonzero coefficient requires $a^r=c^q$. Infinite order gives at most one such integer $r=n$. Since $|g|=1$ almost everywhere, $g=dz^nw^t$ for $|d|=1$.

If $|t|>1$, choose a nonidentity $t$th root of unity $u$. The Haar-preserving map $(z,w)\mapsto(z,uw)$ preserves both coordinates of $\phi$ almost everywhere. Intersect a conull injectivity domain with its inverse image under this map and the conull formula domains. On that intersection two distinct points have equal images, a contradiction. The case $t=0$ is excluded by $q\ne0$. Hence $t=\pm1$, forcing $q=\pm p$.

Conversely the identity works for $q=p$, and $(z,w)\mapsto(z,\overline w)$ conjugates $T_p$ to $T_{-p}$. Thus $p\ne\pm q$ gives the advertised nonconjugate systems despite equal entropy and spectral isomorphism.
