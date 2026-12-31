# Chapter VI, §9 — Euclidean sequences for finite families

**Label:** Chapter VI, §9, verification of the extension to finitely many polynomials

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex08-exercise.tex#L121)

**Status:** Solved

For a finite list $F_1,\ldots,F_s$, start with the cover for the first pair. On each branch compute the generic gcd of its last nonzero term and $F_3$, intersecting the new conditions with the old ones. Continue through $F_s$, taking gcd with zero in the usual way. Inductively each branch's surviving polynomial specializes to a gcd of all inputs processed so far. Finitely many refinements of finite covers remain finite. Pseudo-dividing the original inputs by the final gcd gives the simultaneous cofactor identities wherever the gcd is nonzero.

For polynomials in $x,y$ use $y$ as the division variable over the field $\Phi(x)$. A coefficient polynomial $d(\tau;x)$ vanishes there exactly when every coefficient in $x$ vanishes. A nonzero condition is the disjunction that at least one such coefficient is nonzero. Distributing these finite alternatives produces a cover in the parameters alone. The same argument then proves the gcd and cofactor assertions over $\Phi(x)[y]$.
