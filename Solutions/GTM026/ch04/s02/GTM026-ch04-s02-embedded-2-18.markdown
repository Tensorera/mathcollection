# Chapter 4, Section 2, 2.18 Minimal Realization Theorem.

**Label:** 2.18 Minimal Realization Theorem.

[Source, lines 270–288](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch04-s02-free-algebraic-theories-the-minimal-realization-of-systems.tex#L270)

**Status:** Solved

Let $U$ forget dynamics, $F\dashv U\dashv G$, so $UF=X^{@}$ and $UG=X_{@}$ in ordinary composition notation. The bijections
$$\mathcal K(UFA,B)\cong\mathrm{Dyn}(X)(FA,GB)\cong\mathcal K(A,UGB)$$
are natural in both arguments. Explicitly coextend the given map into $GB$ and restrict along the free unit. Conversely extend the given map from $A$ freely and follow by the cofree counit. The two universal properties make these inverse. Thus $X^{@}$ preserves coequalizers and also epimorphisms, since equality after precomposition by $X^{@}e$ transposes to equality after precomposition by $e$.

For completeness, write $T=X^{@}$ and factor an algebra map as $A\xrightarrow e C\xrightarrow m B$. If $T$ preserves the left class, the square with sides $Te,m$ and horizontal maps $e\circ\xi_A,\xi_B\circ Tm$ gives a unique filler $\xi_C:TC\to C$. The unit and multiplication equations follow on composing with the monomorphism $m$ by naturality and the algebra laws on $B$. Equivalently cancel $e$ and $T^2e$ after precomposition. This supplies the factor dynamics via 2.13.
