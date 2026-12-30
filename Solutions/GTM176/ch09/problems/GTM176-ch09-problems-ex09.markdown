# GTM176 · Problem 9-9

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (b) the distance is $d_{\breve g}(\gamma_1(t),\gamma_2(t))$ (misprint $\gamma_2(2)$); a region is a connected open set

We use the ideal boundary: the unit circle for the Beltrami–Klein and Poincaré models, $\mathbb R\cup\lbrace \infty\rbrace$ for the half-plane $U=\lbrace y\gt 0\rbrace$ with the metric $(dx^2+dy^2)/y^2$. A maximal geodesic has two ideal endpoints, which determine it.

**(b) Step 1.** *Two distinct maximal geodesics are asymptotically parallel if and only if they have a common ideal endpoint.* Let $\gamma_1,\gamma_2$ be unit-speed. Use an isometry of $U$ so that the endpoint of $\gamma_1$ for $t\to+\infty$ is $\infty$ and $\gamma_1(t)=(0,e^t)$. If $\gamma_2$ also tends to $\infty$ for $t\to+\infty$, $\gamma_2(t)=(x_0,ce^t)$ and $d(\gamma_1(t),\gamma_2(t))\le|\log c|+\frac{|x_0|}{ce^t}$ is bounded. If $\gamma_2(t)$ tends to a real endpoint as $t\to+\infty$, its $y$-coordinate tends to $0$, and since $d((x,y),(x',y'))\ge|\log(y/y')|$, the distance tends to $\infty$. The same holds for $t\to-\infty$. As both directions of parametrization are allowed, the claim follows.

**Step 2.** *Ideal triangles.* Let $\gamma_1,\gamma_2,\gamma_3$ be distinct geodesics, any two with a common ideal endpoint. If all three had a common endpoint, take it to be $\infty$: they are three vertical lines in $U$, and a connected open set whose boundary is contained in their union is a component of the complement, with at most two of them in its boundary (or $U$ itself). So this is impossible. So the endpoints are $\lbrace a,b\rbrace ,\lbrace a,c\rbrace ,\lbrace b,c\rbrace$ with three distinct ideal points. The complement of the three geodesics in the disk consists of three half planes, bounded by one geodesic each, and one region bounded by all three. This region is the ideal triangle.

**Step 3.** The isometry group acts transitively on triples of distinct points of $\mathbb R\cup\lbrace \infty\rbrace$: the real Möbius transformations and $z\mapsto-\bar z$ are isometries of $U$, and a real projective transformation of $\mathbb R\cup\lbrace \infty\rbrace$ (determinant positive or negative) can take three points to any three points. So all ideal triangles are congruent to the one with vertices $-1,1,\infty$: $\lbrace |x|\lt 1,\ x^2+y^2\gt 1\rbrace$. Its area is

```math
\int_{-1}^1\int_{\sqrt{1-x^2}}^\infty\frac{dy}{y^2}dx=\int_{-1}^1\frac{dx}{\sqrt{1-x^2}}=\pi
```

(monotone convergence). So all ideal triangles in $\mathbb H^2$ have area $\pi$.

**(a)** By Problem 9-2 with $K=-1/R^2$ a geodesic triangle with angles $\theta_i$ has area $R^2(\pi-\theta_1-\theta_2-\theta_3)\lt \pi R^2$. *$\pi R^2$ is the least upper bound:* let $R=1$ and let $T$ be a Euclidean equilateral triangle inscribed in the unit circle of the Beltrami–Klein model, an ideal triangle. The triangles $T_n=(1-\frac1n)T$ are geodesic triangles, increasing in $n$, with $\bigcup\mathop{\mathrm{Int}}T_n=\mathop{\mathrm{Int}}T$. So $\mathop{\mathrm{Area}}(T_n)\to\mathop{\mathrm{Area}}(T)=\pi$. For general $R$ areas are multiplied by $R^2$. $\blacksquare$
