# GTM036 · 22J

- **Statement:** [ch05-ex07-problems.tex · 22J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex07-problems.tex)
- **Status:** Solved

(a) Compact sets lie inside some radius $r_k$ disk. For $r_m>r_k$ Cauchy estimates and the power series give
```math
p_k(f)\le\sum_n\vert a_n\vert r_k^n\le p_m(f)/(1-r_k/r_m).
```
Conversely every sequence satisfying these absolute sum tests defines a holomorphic function by local uniform convergence with the stated Taylor coefficients. This proves bijectivity and bicontinuity.

(b) By 22F the coefficients of a dual element satisfy $\vert b_n\vert\le C r_k^n$ for some $k$. The Laurent series thus converges outside that radius and vanishes at infinity. On any intermediate circle of radius between $r_k$ and one, termwise integration against $f$ gives $\sum a_nb_n$ by absolute convergence. Thus this germ represents the transpose by 22D. The transpose of a topological isomorphism is a strong isomorphism since both maps preserve bounded sets. Apply 22D(d) to conclude.

(c) Put $b_n(z)=T(w\mapsto w^n)(z)$. For each $r<1$ continuity gives constants $C$ and $s<1$ with $\sup_{\vert z\vert\le r}\vert b_n(z)\vert\le Cs^n$ by testing monomials in the seminorm estimate. Thus $B(\zeta,z)=\sum b_n(z)\zeta^{-n-1}$ is locally uniformly convergent on the specified exterior, including across the unit circle, satisfies (i–iii), and represents $T$ by (b) or Taylor truncation. Conversely testing monomials recovers every Laurent coefficient on any admissible circle, proving uniqueness as an exterior kernel by analyticity and vanishing at infinity.

Given (i–iii), take the Laurent coefficients by integrating $\zeta^n B(\zeta,z)$ on any fixed circle of radius $R>1$ with the factor $1/(2\pi i)$. They are holomorphic in $z$ by joint continuity and Morera, and independent of $R$. On compact $z$ disks they are bounded by $C_R R^{n+1}$ by (i). For each $r<1$ choose $r<r_1<1$ and use (ii) on the larger disk to get some $s<1$ with $\limsup_n\vert b_n(z)\vert^{1/n}\le s$ there by the Laurent radius formula. Hartogs' lemma on locally uniformly upper bounded subharmonic functions $n^{-1}\log\vert b_n\vert$ therefore gives uniform bounds $C t^n$ on the closed radius-$r$ disk for $s<t<1$. For clarity, failure yields points tending to an interior point with a subsequence above $\log t$. The submean inequality on disks of fixed small radius centered at these points and reverse Fatou using the common upper bound give limsup at most $\log s$ (enlarge $s$ slightly if zero), since disk indicators converge almost everywhere. This is impossible.

Consequently $\sum a_n b_n(z)$ converges uniformly there with bound $C p_m(f)/(1-t/r_m)$ for $r_m>t$. It defines a holomorphic output continuously and linearly. On a circle of radius between $t$ and one termwise integration recovers exactly this sum. The value is independent of the admissible radius by contour deformation.
