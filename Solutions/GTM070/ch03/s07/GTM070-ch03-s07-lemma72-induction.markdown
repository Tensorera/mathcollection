# Lemma 7.2. Inductive definition of φ_n

**Label:** Lemma 7.2. Inductive definition of φ_n

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s07-the-relation-between-the-fundamental-group-and-the-first-homology-group.tex#L93-L183)

Choose paths $P_x$ from $x_0$ to $x$, taking $P_{x_0}$ constant. Set $\varphi_0(x)=P_x$. For an $n$-cube $T$ define $\varphi_nT$ on $I\times I^n$ with first coordinate $s$ by prescribing its face at $s=1$ to be $T$ and its restrictions to $I$ times each face $F$ of the cube to be $\varphi_{n-1}(T|_F)$. These prescriptions agree on intersections by induction and by the terminal-face condition.

For a nondegenerate cube whose vertices all map to $x_0$, choose $\varphi_nT(s,x)=T(x)$. Its faces have the same property, so this agrees with the prescriptions. For other nondegenerate cubes extend the prescribed map using a retraction of $I^{n+1}$ onto $(\{1\}\times I^n)\cup(I\times\partial I^n)$. Such a retraction sends a point to the far exit point of the ray from $(-1,1/2,\ldots,1/2)$ through it. The exit time is the minimum of the positive times to the terminal or side faces, with a parallel direction contributing infinity. It varies continuously and fixes the specified faces.

For a degenerate $T$, delete all coordinates on which it is independent, obtaining its unique nondegenerate core $T'$ and coordinate projection $p$. Define $\varphi_nT(s,x)=\varphi_{\dim T'}T'(s,p(x))$. This agrees with the face prescriptions. For a deleted coordinate both faces give the same core, and for a retained coordinate the assertion follows by the face rule for $T'$ and deletion of any further redundant coordinates. This also agrees with the based-cube rule. Thus degeneracies map to degeneracies. Extend linearly. The face at $s=0$ has every vertex equal to $x_0$ by the original path choices.

**Source defect.** Line 113 writes $A_2\varphi_2T$ during the construction for a 1-cube. The dimensionally consistent face is $A_2\varphi_1T$.
