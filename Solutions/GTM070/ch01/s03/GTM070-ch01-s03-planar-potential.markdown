# §3. Planar potential problem

**Label:** §3. Planar potential problem

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch01-s03-some-examples-of-problems-which-motivated-the-development-of-homology-theory-in.tex#L6-L40)

Write $\omega=P\,dx+Q\,dy$. A potential exists exactly when every piecewise smooth closed path has integral zero. Necessity follows by integrating the derivative of the potential along the path. Conversely an open connected Euclidean set is polygonally connected, since each polygonal component is open and its complement is open. Fix $a$ and set $F(x)=\int_a^x\omega$. Traversing one path and reversing another proves independence of path. Appending a short coordinate segment and taking the difference quotient gives $F_x=P$ and $F_y=Q$.

Since the coefficients are $C^1$, equality of mixed derivatives gives $P_y=Q_x$. On a convex set this suffices. Indeed define $F(x)=\int_0^1V(a+t(x-a))\cdot(x-a)\,dt$. Symmetry of the derivative matrix makes the integrand after differentiation in $x_j$ equal to $\frac d{dt}[tV_j(a+t(x-a))]$, so $\partial_jF=V_j(x)$. The punctured-plane field in the text has $P_y=Q_x=(y^2-x^2)/(x^2+y^2)^2$ but restricts to $dt$ on the positively parametrized unit circle. Its nonzero period rules out a potential.
