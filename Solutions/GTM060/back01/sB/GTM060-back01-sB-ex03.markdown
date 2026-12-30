# GTM060 · App. 1 B, 3

- **Statement:** [back01-ss02-b-the-curvature-form.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss02-b-the-curvature-form.tex)
- **Status:** Solved
- **Check:** "convex surface" is a closed smooth surface bounding a convex body

By the problem in subsection C (its proof does not use the present one), $\Omega=K\thinspace dS$ with $K=k_1k_2$, the product of the principal curvatures, and $K\thinspace dS=N^\ast (dS_{S^2})$, where $N:M\to S^2$ is the map of outward unit normals: at each point the operator $dN$ is symmetric with eigenvalues $\pm(k_1,k_2)$ and determinant $k_1k_2$. So

```math
\int_M\Omega=\int_MN^*dS_{S^2}=\deg N\cdot4\pi .
```

*The degree is $1$.* Let $M$ bound the convex body $B$ and let $e\in S^2$ be a regular value of $N$. If $N(x)=e$, then by convexity $B$ lies in the half-space below the tangent plane at $x$, so $x$ is a point of $M$ where $(\cdot,e)$ takes its maximum on $B$. Conversely at a point of maximum the normal is $e$. So $N^{-1}(e)$ is the set of points of maximum, which is not empty and convex. As $e$ is a regular value, $N^{-1}(e)$ is discrete, so it is one point $x$. At this point $K\neq0$, and by convexity both principal curvatures have the same sign, so $K\gt 0$ and the point is counted with the sign $+$. So $\deg N=1$ and $\int_M\Omega=4\pi$. $\blacksquare$
