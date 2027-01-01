# Remarks after Theorem 5.19 (2)

**Label:** Remarks after Theorem 5.19 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-remarks.tex#L164)

For a circle-valued continuous function define $D_Tf=(f\circ T)/f$. The first stage beyond constants consists of functions whose $D_T$ is constant, precisely the circle-valued eigenfunctions. Iterating the construction gives the groups $G_r(T)=\{f:D_T^rf=1\}$ for $r\ge1$. For minimal systems $G_1$ consists of constants since invariant continuous functions are constant on dense orbits. Multiplicativity of $D_T$ makes each a group, and they increase with $r$. Under a conjugacy $\phi T=S\phi$ one has $D_T(f\circ\phi)=(D_Sf)\circ\phi$. Thus the entire hierarchy, its difference operator and uniform density of the span of its union are preserved by conjugacy.

For example the minimal skew translation $(x,y)\mapsto(x+a,y+x)$ with irrational $a$ has $D_T e^{2\pi iy}=e^{2\pi ix}$ and $D_T e^{2\pi ix}=e^{2\pi ia}$. Products generate all torus characters and their span is dense. This illustrates the extension beyond ordinary eigenfunctions.

For completeness, minimality in this example follows from Weyl's polynomial equidistribution theorem. At time $n$ the coordinates modulo one are $x+na$ and $y+nx+\binom n2 a$. Every nonzero integral linear combination has irrational leading coefficient, so every forward orbit is dense. The second coordinate character is not an eigenfunction.

The remark specifies no particular invariant. Here is a complete isomorphism criterion using the groups suggested by §3.3, with evaluation data to handle all minimal systems, including those with finite cyclic factors. Take quasi-discrete spectrum to mean that the span above is uniformly dense in $C(X)$. For a nonempty minimal system put $G(T)=\bigcup_r G_r(T)$ and mark the homomorphisms
$$
e_x:G(T)\to\mathbb T,\qquad e_x(f)=f(x).
$$
Two such systems $(X,T),(Y,S)$ are conjugate iff there is a group isomorphism $A:G(S)\to G(T)$ commuting with the differences and satisfying $e_x\circ A=e_y$ for **some** $x\in X,y\in Y$. Equivalently one can fix any $x$ in advance and allow $y$ to vary. Necessity follows by pullback, taking $y=\phi(x)$.

Indeed, write $U_T f=f D_T f$. Then $A U_S=U_T A$, also for inverse iterates since composition with the inverse preserves every group. Consequently
$$
(Af)(T^n x)=f(S^n y)\qquad(n\in\mathbb Z).
$$
The map $z\mapsto ((Af)(z))_{f\in G(S)}$ embeds $X$ into the product of circles indexed by $G(S)$, since uniform density gives point separation and $X$ is compact. Likewise $w\mapsto(f(w))_f$ embeds $Y$. Their images are the closure of the same sequence of orbit vectors by minimality. Identifying equal vectors gives a homeomorphism carrying $T^n x$ to $S^n y$, hence a conjugacy by continuity. This proves an extension without attributing a specific formulation to the cited papers.

In the discrete-spectrum case the same argument works with $G_2$ alone, since minimality makes the modulus of each nonzero eigenfunction a positive constant. For each eigenvalue there is a unique eigenfunction normalized to equal one at a chosen point (the ratio is invariant). Matching these normalized functions for equal eigenvalues and fixing constants gives the required isomorphism, since products preserve normalization. This recovers Theorem 5.19.
