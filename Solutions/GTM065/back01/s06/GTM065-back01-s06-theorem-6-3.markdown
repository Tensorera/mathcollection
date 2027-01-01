# Appendix, Theorem 6.3 — the U(p,q) non-abelian Hodge correspondence

**Label:** Appendix, Theorem 6.3 — the U(p,q) non-abelian Hodge correspondence

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s06-u-p-q-higgs-bundles-and-hitchin-equations.tex#L16)

Use the signature form of §6.1. Its matrix is $J=\operatorname{diag}(I_p,-I_q)$. Differentiating preservation of this form gives $A^*J+JA=0$, so the off-diagonal blocks of a Lie algebra element are $B,B^*$ with $B$ of size $p\times q$. This fixes the conflicting signs in the matrix displays of §6.1. Here adjoints use the positive metric of the reduction.

For the topology invoke the real reductive non-abelian Hodge theorem in its fixed central-curvature form. It identifies both the polystable Higgs quotient and the reductive connection quotient homeomorphically with the quotient of solutions by compact gauge. Here the group is real reductive with maximal compact $U(p)\times U(q)$, complexification of that compact subgroup $\mathrm{GL}(p)\times\mathrm{GL}(q)$ and complexified isotropy representation the two off-diagonal blocks. The base is a compact Riemann surface, the compact bundle has degrees $(a,b)$ and the prescribed curvature is scalar with slope $(a+b)/(p+q)$ as in (2.8). We use the holonomy convention of Proposition 6.1 for $\Gamma$. The topological assertion uses the analytic theorem, since existence alone would not imply continuity of the inverse.

Explicitly, Theorem 6.2 supplies a harmonic reduction for $D\in\mathcal B_0^+$. Write $D=\nabla+\Psi$ and $\Phi=\Psi^{1,0}$, so $\Psi=\Phi+\Phi^*$. The off-diagonal curvature equation is $d_\nabla\Psi=0$. Together with $d_\nabla^*\Psi=0$ it gives $\bar\partial_\nabla\Phi=0$ since the Hodge star acts by opposite imaginary scalars on the two types and two-forms of pure type vanish. Thus $\nabla^{0,1}$ defines the two holomorphic bundles and $\Phi$ is holomorphic. The diagonal curvature equations are exactly (6.3), giving polystability by Theorem 6.4.

Conversely take the orthogonal sum of the metrics of Theorem 6.4 on the stable factors of a polystable pair. All slopes agree, and (3.7) for a block metric is (6.3). For a factor supported on one side this is just the stable bundle metric theorem. With $\nabla=D_V\oplus D_W$, the same type computation in reverse gives a harmonic reduction of $D=\nabla+\Phi+\Phi^*$ preserving $h_V\oplus(-h_W)$ with curvature $\lambda$. Theorem 6.2 gives reductivity. These are the two descriptions of the same solution modulo compact gauge. Proposition 6.1 now gives the first homeomorphism.

**Stable locus.** Transport the Hermitian orthogonal direct-sum definition of reducibility from §2 to $(\mathbb E,H)$ in §6.1. This means a proper nonzero invariant **nondegenerate** subspace of holonomy, since its orthogonal complement is invariant and parallel transport gives the bundle splitting. A polystable but nonstable pair splits into at least two equal-slope graded factors. The sum metric above therefore gives such a splitting of $D$. Conversely, for a reductive $D$ with such a splitting each summand is reductive (a direct summand of a semisimple holonomy module), with the same scalar curvature. Take harmonic reductions separately by Theorem 6.2 and sum them. The resulting graded Higgs summands have the same slope by tracing (6.3) and integrating, since the commutator has trace zero. Thus the corresponding pair fails stability. This proves the restriction with the orthogonal convention, including the subspace topology.

Section 6.1 does not explicitly define irreducibility anew. If $\mathcal R^*$ instead requires ordinary complex irreducibility, the restriction is false. On a curve of genus at least two take $p=q=1$, $V=W=\mathcal O_X$ and $\beta=\gamma=\omega$ for a nonzero holomorphic differential. Neither proper graded line is invariant, so the pair is stable. Constant unit metrics solve (6.3), yet
$$
D=d+\begin{pmatrix}0&1\\1&0\end{pmatrix}(\omega+\bar\omega)
$$
preserves both lines spanned by $(1,\pm1)$. Both are isotropic, explaining why this does not contradict the orthogonal version.
