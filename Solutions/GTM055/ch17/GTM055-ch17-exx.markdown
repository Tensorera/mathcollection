# Chapter 17 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L285-L295)

**Status:** Solved

Operators preserving a linear manifold $L$ are closed under linear combinations and composition and include the identity. For continuous $T$ preserving $L$, $T(\overline L)\subset\overline{T(L)}\subset\overline L$. Arbitrary intersections of invariant closed subspaces are invariant. Their closed linear span is invariant by linearity and the closure observation. These are the lattice meet and join, including the empty-family extremes $E$ and zero. If $I\in\mathcal A$, the manifold $\mathcal Ax_0$ contains $x_0$ and is invariant by multiplication. Its closure lies in every closed invariant subspace containing $x_0$, proving minimality.

(i) The closure of $\mathcal Ax$ is invariant. For a transitive algebra on a space of dimension at least two it cannot vanish for $x\ne0$, since then the line through $x$ would be invariant. It must therefore equal $E$. The same conclusion holds in dimension one for a unital or nonzero algebra. Conversely if every nonzero vector has dense orbit, an invariant closed subspace containing one contains the whole space. The assertion as printed for arbitrary subalgebras has the exceptional case $E=\mathbb C$, $\mathcal A=\{0\}$, whose invariant-subspace lattice is trivial although its orbits are zero. For $\mathcal P(T)$ there is no exception because it contains $I$. A closed subspace is invariant under $T$ exactly when invariant under every polynomial in $T$, proving the claimed equivalence.

(ii) Commuting with each member of a family is preserved under linear combinations and products, and the identity commutes with everything. Thus $\mathcal T'$ is a unital subalgebra. By definition the closed invariant subspaces of $\{T\}'$ are exactly the hyperinvariant subspaces of $T$, giving the equivalence with transitivity.

(iii) Every bounded operator commutes with scalar operators. If $S$ commutes with every bounded operator, fix $x\ne0$ and choose $f\in E^*$ with $f(x)=1$. For every $y$, commute $S$ with $v\mapsto f(v)y$ and evaluate at $x$ to obtain $Sy=f(Sx)y$. Thus $S$ is scalar. The same rank-one maps send $x$ to arbitrary $y$, proving transitivity of $\mathcal L(E)$ and hence triviality of hyperinvariant subspaces for scalar operators. The zero space is immediate.

(iv) For $ST=TS$, $Tx=0$ implies $T(Sx)=0$ and $S(Tx)=T(Sx)$ belongs to the range. Thus both the kernel and range are invariant under the commutant, as is the range closure. For nonscalar $T$ and every $\lambda$, $A=\lambda I-T$ is nonzero and has the same commutant as $T$. Absence of nontrivial hyperinvariant subspaces forces $\ker A=0$ because it is proper, and $\overline{A(E)}=E$ because it is nonzero. Hence $T$ has no eigenvalues and $\ker(\lambda I-T^*)=A(E)^a=0$ by Problem 16I. The adjoint has no eigenvalues either.
