# Proposition 9.3

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch09-s02-local-properties-of-singular-points.tex#L140)

**Label:** Proposition 9.3

**Status:** Solved

Choose the Puiseux parametrization $x=t^\nu$, $y=Q(t)=\sum_i\alpha_i t^{\lambda_i}$, with $x$ transverse to the branch. Let $b=\lambda_{a(1)}$ be the first exponent not divisible by $\nu$. Every earlier term is a polynomial term in $x$. Put $P(x)=\sum_{\lambda_i<b}\alpha_i x^{\lambda_i/\nu}$. The smooth germ $L:y=P(x)$ has intersection number $\operatorname{ord}_t(Q(t)-P(t^\nu))=b$ by the branch valuation formula. It is an algebraic germ since the sum is finite.

Conversely a nonsingular germ whose tangent differs from that of the branch has intersection multiplicity $\nu\le b$. For a tangent smooth germ, use the formal implicit-function theorem to write its equation as a unit times $y-H(x)$ in coordinates with the branch tangent horizontal. After substitution, $H(t^\nu)$ has only exponents divisible by $\nu$. It cannot cancel the nonzero coefficient of $t^b$ in $Q(t)$, so the intersection order is at most $b$. If an initial tangent term linear in $x$ is present, subtract it from $y$ first, which does not change the first exponent not divisible by $\nu$. This proves maximality.
