# Theorem 5.18 (Halmos and von Neumann)

**Label:** Theorem 5.18 (Halmos and von Neumann)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-remarks.tex#L94-L140)

(i) implies (ii). Let $\rho$ be the compatible invariant metric and $x_0$ a point with dense bilateral orbit. On this orbit put $T^mx_0*T^nx_0=T^{m+n}x_0$. This is well defined even when the orbit is periodic, since any difference of two exponents representing the same point fixes $x_0$. The orbit is an abelian group with identity $x_0$ and inverse given by negating the exponent. Invariance of $\rho$ and the triangle inequality give

$\rho(u*v,u'*v')\le\rho(u,u')+\rho(v,v')$.

Inversion is an isometry, since $\rho(T^{-m}x_0,T^{-n}x_0)=\rho(T^nx_0,T^mx_0)$. Completeness and density extend multiplication and inversion continuously to $X$. The group identities hold everywhere because they hold on dense tuples of orbit points and both sides are continuous. Thus $X$ is a compact metric abelian group. Translation by $Tx_0$ equals $T$ on the orbit and hence everywhere. Its generating powers are dense, so Theorem 5.4 proves minimality.

(ii) implies (iii). Conjugacy preserves minimality and carries eigenfunctions by pullback. For a rotation by $a$ every character $\gamma$ satisfies $\gamma(ax)=\gamma(a)\gamma(x)$. Finite character sums form a conjugation-closed algebra containing constants and separating points by the character separation theorem for compact abelian groups. Stone–Weierstrass gives uniform density, proving topological discrete spectrum.

(iii) implies (iv) because every orbit is dense in a minimal system.

(iv) implies (i). Choose a finite or countable family of normalized eigenfunctions $f_j$ with dense linear span as after Definition 5.9. Set $\rho(x,y)=\sum_j2^{-j}|f_j(x)-f_j(y)|$. Uniform convergence follows from the bound $2$ for each difference. The triangle inequality is termwise and point separation follows from density of the span. Thus $\rho$ is a metric. It is continuous in the original variables by uniform convergence, so the identity from the original compact space to the new metric space is a continuous bijection and hence a homeomorphism. Finally $|\lambda_j|=1$ gives $\rho(Tx,Ty)=\rho(x,y)$. This proves (i).
