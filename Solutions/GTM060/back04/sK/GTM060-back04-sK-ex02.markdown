# GTM060 · App. 4 K, 2

- **Statement:** [back04-ss11-k-legendre-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss11-k-legendre-manifolds.tex)
- **Status:** Solved
- **Check:** the local normal forms of the singularities (cuspidal edge, swallowtail, $D_4^+$) are quoted from the classification of Legendre singularities in the book

Let the ellipsoid $\mathcal E$ be $\frac{x^2}A+\frac{y^2}B+\frac{z^2}C=1$, $A=a^2\gt B=b^2\gt C=c^2$, and let $\mathcal E_t$ be the surface obtained by laying out the length $t$ on the interior normals.

**1. Where $\mathcal E_t$ is singular.** Along a line of curvature with arc length $s$ and radius of curvature $\rho_i$, $\frac d{ds}(\mathbf r+tN)=(1-t/\rho_i)T_i$. So $\mathcal E_t$ is a smooth immersed surface except at the images of the points where $t$ is equal to one of the principal radii $\rho_1\ge\rho_2$. These points lie on the focal surface (caustic) of the ellipsoid, which has two sheets.

**2. Principal radii.** Let $u\ge v$ be the ellipsoidal coordinates of a point of $\mathcal E$: the nonzero roots of $\frac{x^2}{A-s}+\frac{y^2}{B-s}+\frac{z^2}{C-s}=1$; $C\le v\le B\le u\le A$. The principal directions are the normals $W=\big(\frac{x_i}{A_i-s}\big)$ to the confocal surfaces $s=u$, $s=v$ ($A_1=A$, $A_2=B$, $A_3=C$). Let $h$ be the distance from the centre to the tangent plane, so the unit normal is $h(x_i/A_i)$. The normal curvature in the direction $W$ is $h\sum\frac{W_i^2}{A_i}\big/\sum W_i^2$. As $\frac1{A_i(A_i-s)^2}=\frac1s\Big(\frac1{(A_i-s)^2}-\frac1{A_i(A_i-s)}\Big)$ and $\sum\frac{x_i^2}{A_i(A_i-s)}=\frac1s\Big(\sum\frac{x_i^2}{A_i-s}-\sum\frac{x_i^2}{A_i}\Big)=0$, the curvature is $h/s$. With $h^{-2}=\sum x_i^2/A_i^2=\frac{uv}{ABC}$ we get

```math
\rho_1=\frac uh=\frac{u^{3/2}v^{1/2}}{abc},\qquad\rho_2=\frac vh=\frac{u^{1/2}v^{3/2}}{abc} .
```

**3. Types of singular points.**
- *Cuspidal edge ($A_2$):* $t=\rho_i\ne\rho_j$ and $\rho_i$ has nonzero derivative along its own line of curvature. This is the general case: the images of the curves $\lbrace \rho_i=t\rbrace$ on $\mathcal E$ are cuspidal edges of $\mathcal E_t$.
- *Swallowtail ($A_3$):* the derivative of $\rho_i$ along its own line of curvature is zero, the second derivative is not. $\rho_1$ is a monotone function of $u$ on its line $v=$ const, and as a function of the arc length $u$ is stationary (with nonzero second derivative) only at its end values $u=A$, $u=B$, i.e. on the planes of symmetry. So the swallowtails for $\rho_1$ lie over the section $x=0$ ($u=A$) and over the part $u=B$ of the section $y=0$; for $\rho_2$ over the section $z=0$ ($v=C$) and the part $v=B$ of the section $y=0$.
- *Umbilical points, $u=v=B$:* four points on the section $y=0$, with $\rho_1=\rho_2=\frac{b^3}{ac}$. There the sphere of this radius touching $\mathcal E$ has with $\mathcal E$ a pencil of quadrics containing a pair of planes: the tangent plane $l_1=0$ (a limiting plane of circular sections) and another plane $l_2=0$ through the point, of the second family of circular sections. So on $\mathcal E$ the function "square of the distance to the centre of the sphere minus $\rho^2$" is a constant times $l_1l_2$, and its lowest term is a constant times $\sigma(\sigma^2+\eta^2)$, where $\sigma,\eta$ are orthogonal coordinates in the tangent plane, $\eta$ along $y$ ($l_1|_ {\mathcal E}\sim\sigma^2+\eta^2$ because the point is umbilical, $l_2|_ {\mathcal E}\sim\sigma$). This cubic form has one real linear factor, so the singularity is $D_4^+$ (the "purse").

**4. Transitions.** The special moments are the values of $\rho_i$ at the six vertices and at the umbilical points:

```math
\begin{array}{lcc}&\rho_2&\rho_1\\(\pm a,0,0):&c^2/a&b^2/a\\(0,\pm b,0):&c^2/b&a^2/b\\(0,0,\pm c):&b^2/c&a^2/c\\\text{umbilics}:&b^3/ac&b^3/ac\end{array}
```

*The sheet $\rho_2$.* On the section $y=0$, $\rho_2$ grows from $(\pm a,0,0)$ through the umbilical points to $(0,0,\pm c)$; on the section $z=0$ it grows from $(\pm a,0,0)$ to $(0,\pm b,0)$, where it has a saddle.
- $t\lt c^2/a$: $\mathcal E_t$ is smooth and convex.
- $t=c^2/a$: singularities appear at the points over $(\pm a,0,0)$. After that the set $\lbrace \rho_2=t\rbrace$ consists of two closed curves around these vertices; each gives a closed cuspidal edge with two swallowtails over the section $z=0$.
- $t=c^2/b$ (saddle): these swallowtails, coming in pairs from both sides, merge and disappear at the points over $(0,\pm b,0)$. The two curves reconnect into two closed curves, one around each of $(0,0,\pm c)$.
- $t=b^3/ac$: the curves pass through the umbilical points. After that each curve crosses the section $y=0$ on its part $v=B$ and carries two swallowtails there.
- $t=b^2/c$: the curves shrink to the points $(0,0,\pm c)$, these swallowtails merge in pairs, and the singularities of this sheet disappear.

*The sheet $\rho_1$.* It grows along the same two paths from $(\pm a,0,0)$ to $(0,0,\pm c)$ and to $(0,\pm b,0)$, where it has a saddle.
- $t=b^2/a$: singularities appear over $(\pm a,0,0)$; after that there are two closed cuspidal edges, each with two swallowtails over the part $u=B$ of the section $y=0$.
- $t=b^3/ac$: these swallowtails reach the umbilical points and pass, through the $D_4^+$ transition, to the other sheet: near an umbilical point the swallowtail over the section $y=0$ lies on the edge of $\rho_1$ before this moment and on the edge of $\rho_2$ after it.
- $t=a^2/b$ (saddle): the curves $\lbrace \rho_1=t\rbrace$ meet at $(0,\pm b,0)$ and reconnect into two curves around $(0,0,\pm c)$. At this moment two pairs of swallowtails are born over the section $x=0$, so that each new edge has two of them.
- $t=a^2/c$: the curves shrink to $(0,0,\pm c)$ and the last singularities disappear.
- $t\gt a^2/c$: $\mathcal E_t$ is again a smooth closed convex surface, which approaches a large sphere as $t\to\infty$.

The order of the moments depends on the axes. Always $c^2/a\lt c^2/b\lt b^2/c$, $b^2/a\lt a^2/b\lt a^2/c$ and $c^2/a\lt b^2/a\lt b^3/ac\lt b^2/c\lt a^2/c$. But the umbilical moment $b^3/ac$ may come before or after the saddle moments: $c^2/b\lt b^3/ac$ if and only if $ac^3\lt b^4$, and $b^3/ac\lt a^2/b$ if and only if $b^4\lt a^3c$.

**5. Sections by the planes of symmetry.** The normals of $\mathcal E$ at the points of the section $z=0$ lie in the plane $z=0$. So the section of $\mathcal E_t$ by this plane contains the curve parallel to the ellipse with semi-axes $a,b$, described in Problem 1, with its own cusps for $b^2/a\lt t\lt a^2/b$, in agreement with the edges of the sheet $\rho_1$ crossing this plane at right angles. The same holds for the other two sections, and these three families give a picture of the whole surface. $\blacksquare$
