# Chapter 16 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L153-L167)

**Status:** Solved

Continuity into $\sigma(E',F')$ is equivalent to continuity of every $x\mapsto\langle Tx,y'\rangle$ on $(E,\sigma(E,F))$. Its continuous dual is $F$, so this is exactly existence of a representing $T^*y'\in F$. Separation gives uniqueness, and bilinearity then gives linearity in $y'$.

(i) Each coordinate $y'\mapsto\langle x,T^*y'\rangle=\langle Tx,y'\rangle$ is continuous for $\sigma(F',E')$. Thus $T^*$ is weakly continuous and its reversed adjoint is $T$. Consequently adjunction is a linear bijection between the weakly continuous operator spaces in opposite directions. Indeed evaluation gives $(aS+bT)^*=aS^*+bT^*$, $(ST)^*=T^*S^*$ for composable maps and $I^*=I$. It is therefore a unital algebra anti-isomorphism for endomorphisms. Applying the product rule to both inverse identities gives $(T^*)^{-1}=(T^{-1})^*$ for weak isomorphisms, and the converse follows by reversing the pairs.

The isometric part of Proposition 16.9 requires extra structure because arbitrary dual pairs have no specified norms. If each norm is the supremum of the pairing against the opposite unit ball, then $\|T\|=\sup_{\|x\|\le1,\|y'\|\le1}|\langle Tx,y'\rangle|=\|T^*\|$, even allowing infinite suprema. Arbitrary norms alone do not suffice. With ordinary norms on four copies of $\mathbb C$ and pairings $xy$ and $2x'y'$, the identity between the first spaces has adjoint multiplication by two.

(ii) The adjoint identity gives $T^*y'=0$ exactly when $y'$ annihilates $T(E)$, and $Tx=0$ exactly when $x$ annihilates $T^*(F')$, by separation on the respective sides.

(iii) Write $R=T^*(F')$. If $T$ is injective, (ii) gives ${}^aR=0$ and the original pairing separates members of $R$. A net $Tx_\lambda$ converges to $Tx$ relatively weakly exactly when $\langle x_\lambda-x,T^*y'\rangle\to0$ for all $y'$, which is precisely convergence in $\sigma(E,R)$. This proves the homeomorphism.

(iv) Factor through $\pi:E\to E/{}^aR$. The induced bijection onto $T(E)$ transports the relative weak topology to $\sigma(E/{}^aR,R)$ by the same coordinate calculation. The projection is open for the quotient topology since saturating an open set takes a union of translates. Thus $T$ is open onto its range exactly when this transported topology equals the quotient topology. Problem P(iii) says this happens exactly when $R$ is $\sigma(F,E)$-closed. In Problem J norm-closed range of a Banach space operator ensures this adjoint closedness, whereas weak openness here concerns the relative topology even on a possibly nonclosed image.
