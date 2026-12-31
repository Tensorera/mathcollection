# Theorem 4.3.4, focal point argument

**Label:** Theorem 4.3.4, focal point argument

[Geometric discussion](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch04-s03-ss01-assumptions.tex#L141) · [Suggested index-form proof](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch04-s03-ss01-assumptions.tex#L143)

**Status:** Solved

Let $\Sigma$ be the local hypersurface orthogonal to the geodesic irrotational frame $Z$ at $x=\gamma(0)$. Assume $\gamma$ exists for all future parameter values and put $\theta_0=\operatorname{div}Z(x)<0$. Choose a parallel spatial orthonormal frame $E_i$ along $\gamma$ and set $V_i(s)=(1-s/b)E_i(s)$ on $[0,b]$. These variations are tangent to $\Sigma$ initially and vanish at the other endpoint.

For the timelike normal geodesic use the transverse index form with spatial derivative term positive and initial boundary term $g(D_{V(0)}Z,V(0))$. Its sum on these three fields is

$\sum_i I(V_i,V_i)=\theta_0+3/b-\int_0^b(1-s/b)^2\operatorname{Ric}(Z,Z)\,ds$.

Indeed the initial trace is $\theta_0$ since $D_ZZ=0$, and the spatial curvature trace supplies the Ricci term. With $\operatorname{Ric}(Z,Z)\ge0$ this sum is negative for $b>3/|\theta_0|$. At least one field has negative index. The focal-point index lemma for a timelike geodesic normal to a spacelike hypersurface then gives a focal point before $b$. In this setting the lemma also follows by writing a test field as $J(s)c(s)$ in an invertible normal Jacobi matrix $J$, using its symmetric logarithmic derivative and integrating by parts. In the absence of a focal point the boundary term cancels and the form equals $\int|Jc'|^2\,ds\ge0$.

But these normal geodesics are integral curves of the smooth frame. The differential of the flow maps a basis tangent to $\Sigma$ to three independent vectors, still orthogonal to $Z$ by the geodesic and commuting-variation equations. Together with $Z$ they make the normal exponential differential nonsingular. This contradicts a focal point. Positive initial expansion is handled backward in time, and if initially zero with strictly positive Ricci it becomes negative immediately by the expansion equation.

The source's reciprocal estimate at lines 135 and 141 uses $1/2$ where the three spatial directions give $1/3$. Also a focal point means singularity of the normal exponential differential. The expansion may diverge on approach, but $f(c)=\infty$ is not a value of a smooth divergence at a point in its domain.
