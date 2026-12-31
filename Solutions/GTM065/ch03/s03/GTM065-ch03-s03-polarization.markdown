# Chapter III, §3 — polarization of invariant polynomials

**Label:** Chapter III, §3 — polarization of invariant polynomials

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L28) · [Polarization formula](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L54)

For a homogeneous polynomial $P$ of positive degree $k$, let $F(A_1,\ldots,A_k)$ be $1/k!$ times the coefficient of $t_1\cdots t_k$ in $P(\sum_jt_jA_j)$. Expanding monomials shows that $F$ is multilinear and symmetric. Setting all $A_j=A$ yields $P(A)$ because the coefficient in $(\sum t_j)^k$ is $k!$. The same coefficient calculation applied to the diagonal of any symmetric multilinear form proves uniqueness.

Inclusion-exclusion evaluates this coefficient as $\sum_{S\subseteq\{1,\ldots,k\}}(-1)^{k-|S|}P(\sum_{j\in S}A_j)$, since every monomial missing some variable cancels and a surviving degree-$k$ monomial must use every variable once. Division by $k!$ gives the printed formula. Simultaneous conjugation leaves each evaluation of $P$ unchanged, hence preserves $F$. Conversely the diagonal restriction of an invariant multilinear form is homogeneous and invariant. In degree zero the assertion reduces to constants.
