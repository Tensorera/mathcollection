# Proposition 5.11.

**Label:** Proposition 5.11.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s05-sheaves-of-modules.tex#L227-L237)

**Status:** Solved

(a) Evaluation takes a germ to the degree-zero homogeneous localization $M_{(\mathfrak p)}$. A homogeneous fraction $m/g$ with equal numerator and denominator degrees and $g\notin\mathfrak p$ defines a section near $\mathfrak p$. Equality of fractions is witnessed by a homogeneous multiplier outside $\mathfrak p$ killing the cross-difference, so equality holds on a neighborhood.

(b) Put $d=\deg f$. Fractions in $M_{(f)}$ define sections on $D_+(f)$ and hence a morphism from the associated affine sheaf. At a point of this chart write $e=\deg g$. A fraction $m/g$ as in (a) becomes the affine fraction $(mg^{d-1}/f^e)/(g^d/f^e)$. Its denominator is outside the corresponding affine prime. This proves surjectivity on stalks. If a fraction vanishes in the homogeneous localization, a homogeneous witness $h$ can likewise be replaced by $h^d/f^{\deg h}$ in the affine ring, proving injectivity.

(c) Part (b) gives quasi-coherence. If $S$ is noetherian then $S_0$ is noetherian and finitely many homogeneous elements $z_j$ of positive degree generate $S$ over $S_0$ by induction on degree. The ring $S$ is finite over $B=S_0[z_j^d]$ since exponents can be reduced modulo $d$. Thus $M$ is finite over $B$. After inverting $f$ use instead the graded subring $B[f]$ with degrees divisible by $d$. In a finite homogeneous generating set for $M$ over $B[f]$, only generators of degree divisible by $d$ contribute to degree zero after localization. Rescale these by powers of $f$ to degree zero. They generate $M_{(f)}$ over $S_{(f)}$. The latter is noetherian since it is finite over the degree-zero localization of $B[f]$, generated over $S_0$ by $z_j^d/f^{\deg z_j}$. This proves coherence.
