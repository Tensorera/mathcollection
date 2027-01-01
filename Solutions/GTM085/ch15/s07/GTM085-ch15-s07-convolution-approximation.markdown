# 15.7.7

**Label:** 15.7.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s07-dual-aspects-helson-sets.tex#L82-L92)

**Source defect.** The second norm condition in line 92 must concern $h_{rj}$, since $f_{rj}$ is undefined.

If $E$ is Helson and $f\in C(E)$, let $F\in\mathbf A$ extend it. Factor $\widehat F(n)=a_nb_n$ with $a_n=|\widehat F(n)|^{1/2}$ and $b_n$ equal to this square root times the phase of $\widehat F(n)$, assigning zero at zeros. Both sequences belong to $\ell^2$. Riesz–Fischer gives $g,h\in L^2$ with those coefficients, and $F=g*h$ by uniqueness. The constant approximating sequence with a single coefficient one satisfies the stated bounds.

Conversely every proposed approximant has $\|f_r\|_{\mathbf A}\leq\sum_j|\alpha_{rj}|\|g_{rj}\|_2\|h_{rj}\|_2\leq c(f)^2$ by Parseval and Cauchy–Schwarz. For $R:\mathbf A\to C(E)$ restriction, let $K_m$ be the closure of the image of the radius-$m$ ball. The approximation property says $C(E)=\bigcup_mK_m$. Each $K_m$ is closed, convex and balanced. By Baire some $K_m$ contains a ball and by convexity and symmetry contains one centered at zero. Thus for a uniform $C$ every $f$ has an approximation $Rg$ of error at most $\|f\|_\infty/2$ with $\|g\|_{\mathbf A}\leq C\|f\|_\infty$. Iterating on residuals produces a convergent series in $\mathbf A$ whose restriction is $f$. Hence $R$ is onto and 15.7.3 proves $E$ Helson.
