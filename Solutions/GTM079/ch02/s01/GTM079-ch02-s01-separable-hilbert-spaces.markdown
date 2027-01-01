# §2.1 — separability and unitary equivalence

**Label:** §2.1 — separability and unitary equivalence

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L54-L56)

By §0.5 a countable basis $(E_n)$ approximates every measurable set $B$ arbitrarily closely in $m(B\triangle E_n)$. Thus $\|\chi_B-\chi_{E_n}\|_2^2=m(B\triangle E_n)$ gives arbitrary indicator approximations. Finite linear combinations of the $\chi_{E_n}$ with coefficients in $\mathbb Q+i\mathbb Q$ form a countable set whose closure contains every simple function by the triangle inequality and $\|\chi_{E_n}\|_2\le1$. Simple functions are dense by truncation followed by uniform step approximation, proving separability.

If both Hilbert spaces are infinite-dimensional, separability gives countably infinite orthonormal bases. Mapping one basis bijectively to the other and extending by norm continuity produces a unitary operator. For finite-dimensional spaces the same argument works precisely when their dimensions agree.

**Source defect.** Line 54 deduces unitary equivalence from separability alone. A one-point probability space and a two-point probability space with two positive masses and the full sigma-algebra have countable bases but $L^2$ dimensions one and two. No linear bijection exists. Thus the unqualified assertion is false. Equality of Hilbert dimensions is required.

For the observation on line 56, $\|\chi_A-\chi_B\|_2^2=m(A\triangle B)$ proves that the indicator of a measure-algebra class is a well-defined $L^2$ vector.

The extra equivalence mentioned on line 54 uses Theorem 2.3. A measure-algebra isomorphism transports simple functions by transporting their level sets, preserving inner products by common refinement. Its inverse does likewise, giving inverse unitaries by density. Uniform simple approximation of bounded functions preserves essential bounds in both directions and passes the product identity to the limit. Conversely a unitary with these boundedness and multiplication properties and its inverse both preserve bounded idempotents (apply the product identity to inverse images). These are exactly indicators modulo zero. The resulting bijection preserves intersections by multiplication, hence order and all existing suprema, including countable unions. It therefore preserves the top element and complements, and squared norms give preservation of measure.
