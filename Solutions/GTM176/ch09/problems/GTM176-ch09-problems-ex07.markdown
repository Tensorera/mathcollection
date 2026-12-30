# GTM176 · Problem 9-7

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the three vertices of a triangle are ordinary vertices

Let the side lengths of $\gamma_2$ be $\lambda$ times those of $\gamma_1$. We may assume $\lambda\ge1$, and by scaling the metric $R=1$. By Problem 9-2 the areas of the interiors are equal, since they are determined by the angles and $K=\pm1$.

**Hyperbolic plane.** Suppose $\lambda\gt 1$. Let $A,B,C$ be the vertices of $\gamma_1$. The sum of the angles is less than $\pi$, so the angle at $A$ is less than $\pi$. The hyperbolic plane is homogeneous and isotropic, and has reflections in geodesics, so there is an isometry taking $\gamma_2$ to a triangle $AB'C'$ with $B'$ on the ray $AB$ and $C'$ on the ray $AC$, $d(A,B')=\lambda d(A,B)$, $d(A,C')=\lambda d(A,C)$. In the Beltrami–Klein model geodesics are straight segments, so the triangles $ABC$ and $AB'C'$ are Euclidean triangles, and $B$, $C$ are interior points of the sides $AB'$, $AC'$. So the interior of $ABC$ is contained in that of $AB'C'$, and the difference contains a nonempty open set. So the areas are different, a contradiction. Hence $\lambda=1$. Then the isometry above takes $\gamma_2$ to the triangle $ABC$.

**Sphere.** Let $a_1,a_2,a_3$ be the side lengths of $\gamma_1$ in cyclic order and $\varepsilon_1,\varepsilon_2,\varepsilon_3\in(-\pi,\pi)\setminus\lbrace 0\rbrace$ the exterior angles, $\varepsilon_i$ at the end of the side $a_i$. A side is a simple arc of a great circle, so $0\lt a_i\lt 2\pi$.

*(1) $\cos a_i$ is determined by the angles.* Let $F=(p,T,N)\in SO(3)$ be the matrix whose columns are the position, the unit tangent and the normal $N=p\times T$. Moving along a geodesic by $a$ replaces $F$ by $F\thinspace B(a)$, where $B(a)$ is the rotation by $a$ in the first two coordinates, and turning by $\varepsilon$ replaces it by $F\thinspace A(\varepsilon)$, where $A(\varepsilon)$ is the rotation by $\varepsilon$ in the last two coordinates. After one circuit $F$ is restored: $B(a_1)A(\varepsilon_1)B(a_2)A(\varepsilon_2)B(a_3)A(\varepsilon_3)=I$. So $A(\varepsilon_1)B(a_2)A(\varepsilon_2)=B(-a_1)A(-\varepsilon_3)B(-a_3)$. Comparing the $(3,3)$ entries,

```math
\cos\varepsilon_3=\cos\varepsilon_1\cos\varepsilon_2-\sin\varepsilon_1\sin\varepsilon_2\cos a_2 .
```

$\sin\varepsilon_i\ne0$, so $\cos a_2$ is determined by the $\varepsilon_i$. Similarly for $a_1,a_3$.

*(2) At most one side has length $\ge\pi$.* A great circle arc of length $\ge\pi$ starting at a vertex $v$ contains $-v$. Two sides have a common vertex $v$; if both have length $\ge\pi$, both contain $-v$, and the triangle is not simple.

By (1) $\cos\lambda a_i=\cos a_i$ for $i=1,2,3$, where $a_i,\lambda a_i\in(0,2\pi)$. If $\lambda\gt 1$, then $\lambda a_i=2\pi-a_i$ and $\lambda a_i\gt \pi$ for all $i$, contradicting (2) for $\gamma_2$. So $\lambda=1$.

*Congruence.* Now the corresponding sides and angles are equal. Choose the element of $O(3)$ that takes a vertex of $\gamma_1$ to the corresponding vertex of $\gamma_2$, the tangent vector of the following side to the corresponding one and the inward normal to the inward normal. Following the sides and turning by equal exterior angles we see that it takes $\gamma_1$ to $\gamma_2$. $\blacksquare$
