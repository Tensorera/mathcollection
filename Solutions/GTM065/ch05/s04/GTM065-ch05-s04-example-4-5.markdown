# Example 4.5 — the Fubini–Study metric on projective space

**Label:** Example 4.5 — the Fubini–Study metric on projective space

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s04-differential-operators-on-a-kahler-manifold.tex#L49)

Put $R=\sum_{j=0}^n|\xi_j|^2$. The expression at line 54 needs absolute squares, since ordinary complex squares can sum to zero away from the origin. Differentiating gives $\partial\bar\partial\log R=R^{-1}\sum_jd\xi_j\wedge d\bar\xi_j-R^{-2}(\sum_j\bar\xi_jd\xi_j)\wedge(\sum_k\xi_kd\bar\xi_k)$. Hence the given form is $(i/2)\partial\bar\partial\log R$, which is closed. Local holomorphic sections of the projective projection differ by multiplication by a nowhere-zero holomorphic function $f$. The potentials then differ by $\log|f|^2$, whose mixed derivative vanishes by a local holomorphic logarithm. The local forms therefore glue. This also identifies the form, up to curvature sign and normalization, with that obtained from the tautological frame of squared norm $R$.

On the section $(1,w)$ write $D=1+|w|^2$. The coefficient of $dw_j\wedge d\bar w_k$ after removing $i/2$ is $(D\delta_{jk}-\bar w_jw_k)/D^2$. These coefficients have Hermitian symmetry. In the source's tensor convention the numerator evaluated on $u$ is $D|u|^2-|\sum_j\bar w_ju_j|^2\ge|u|^2$ by Cauchy–Schwarz. Hence the metric is positive and Kähler. Line 72 interchanges the indices in identifying this tensor contraction with the usual column-matrix quadratic form. Either convention gives the same positivity bound. Finally a unitary matrix preserves $R$ and acts holomorphically, so it preserves the upstairs form and therefore the descended form and its associated metric.
