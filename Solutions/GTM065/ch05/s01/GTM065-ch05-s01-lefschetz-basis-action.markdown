# Proof of Proposition 1.1 — actions of L and Λ

**Label:** Proof of Proposition 1.1 — actions of L and Λ

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s01-hermitian-exterior-algebra-on-a-hermitian-vector-space.tex#L333) · [Adjoint action](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s01-hermitian-exterior-algebra-on-a-hermitian-vector-space.tex#L338)

Put $v_M=z_A\wedge\bar z_B\wedge w_M$ with $A,B$ fixed and disjoint from $M$. Since $\Omega=(i/2)\sum_jz_j\wedge\bar z_j$, the summands indexed by $A\cup B\cup M$ vanish through repeated factors. Every remaining pair has even degree, so it moves past existing factors without a sign. Hence $Lv_M=(i/2)\sum_{j\in M'}v_{M\cup\{j\}}$.

The covectors $z_j,\bar z_j$ are mutually orthogonal for the complexified real inner product, each of squared norm two. The exterior basis is consequently orthogonal with $\|v_M\|^2=2^{a+b+2m}$. Removing a pair divides the squared norm by four. For $j\in M$, adjunction gives $\langle Lv_{M\setminus\{j\}},v_M\rangle=(i/2)\|v_M\|^2=\langle v_{M\setminus\{j\}},\Lambda v_M\rangle$. Because the second slot is conjugate-linear, the required removal coefficient is $\overline{i/2}\,4=-2i=2/i$. All other coefficients vanish by orthogonality. Thus $\Lambda v_M=(2/i)\sum_{j\in M}v_{M\setminus\{j\}}$.
