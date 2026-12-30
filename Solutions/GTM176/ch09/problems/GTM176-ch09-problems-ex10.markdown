# GTM176 · Problem 9-10

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved

Let $\Omega_1,\dots,\Omega_{N_f}$ be the faces, with edges $\gamma_{ij}$ and interior angles $\theta_{ij}$, $j=1,2,3$; $N_e,N_v$ the numbers of edges and vertices. By the Gauss–Bonnet formula for each triangle (oriented in its coordinate disk; the curvatures are taken with respect to the normals pointing into the triangle)

```math
\sum_i\int_{\Omega_i}K\,dA+\sum_{i,j}\int_{\gamma_{ij}}\kappa_Nds+\sum_{i,j}(\pi-\theta_{ij})=2\pi N_f .
```

**Edges.** An edge not contained in $\partial M$ belongs to exactly two triangles, on opposite sides, and the inward normals are opposite, so the integrals of $\kappa_N$ cancel. An edge contained in $\partial M$ belongs to one triangle, whose inward normal is the inward normal of $M$. By the assumption $\partial M$ is a union of edges and (finitely many) vertices, hence, being a closed 1-manifold, a union of edges. So the second sum is $\int_{\partial M}\kappa_Nds$.

**Angles.** The angles at a vertex in $\mathop{\mathrm{Int}}M$ add up to $2\pi$, and those at a vertex on $\partial M$ to $\pi$, because $\partial M$ is smooth. Let $N_v=N_v^i+N_v^b$ and $N_e=N_e^i+N_e^b$, for interior and boundary vertices and edges. Then

```math
\int_MK\,dA+\int_{\partial M}\kappa_Nds=2\pi N_f-3\pi N_f+2\pi N_v^i+\pi N_v^b=-\pi N_f+2\pi N_v-\pi N_v^b .
```

Counting edges by triangles, $3N_f=2N_e^i+N_e^b=2N_e-N_e^b$. $\partial M$ is a union of circles, so $N_v^b=N_e^b=2N_e-3N_f$. So the right side is $-\pi N_f+2\pi N_v-2\pi N_e+3\pi N_f=2\pi(N_v-N_e+N_f)=2\pi\chi(M)$. $\blacksquare$
