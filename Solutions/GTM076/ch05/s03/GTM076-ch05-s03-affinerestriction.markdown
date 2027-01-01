# §5.3.a, restriction of regular forms to an affine open

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch05-s03-sheaves-of-regular-forms.tex#L12)

**Label:** §5.3.a, restriction of regular forms to an affine open

**Status:** Solved

For an $R$-algebra $B$ and $b\in B$, the canonical map $(\Omega_{B/R})_b\to\Omega_{B_b/R}$ is an isomorphism. Indeed a derivation on $B$ with values in a $B_b$-module extends uniquely by $d(a/b^n)=b^{-n}da-na b^{-n-1}db$. Thus both modules represent the same derivation functor.

Let $U=\operatorname{Spec}A$ be any affine open of $X$. On the intersections of $U$ with the affine charts used to construct $\Omega_{X/R}$, refine by principal affine opens of either chart and apply the localization formula. The resulting identifications agree because each sends the differential of a local function to the differential of that same function. More intrinsically, at every point $x\in U$ both module sheaves have stalk $\Omega_{\mathcal O_{X,x}/R}$, and the canonical morphism obtained from the universal derivations induces its identity. Hence $\Omega_{X/R}|_U\cong\Omega_{U/R}\cong\widetilde{\Omega_{A/R}}$.
