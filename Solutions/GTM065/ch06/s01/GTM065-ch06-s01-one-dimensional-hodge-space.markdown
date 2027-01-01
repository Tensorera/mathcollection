# Example 1.4 — the case of a one-dimensional Hodge space H^{1,1}

**Label:** Example 1.4 — the case of a one-dimensional Hodge space H^{1,1}

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s01-hodge-manifolds.tex#L42)

**Riemann surfaces.** On a compact connected Riemann surface every Hermitian fundamental form $\tilde\Omega$ is closed by degree and $c=\int_X\tilde\Omega>0$ by positivity. The complex orientation gives $H_2(X,\mathbf Z)=\mathbf Z[X]$, so $c^{-1}\tilde\Omega$ has integral periods and is the fundamental form of the metric scaled by $c^{-1}$. This proves the first assertion.

**Compact generalization.** Let $X$ be compact Kähler with Kähler form $\Omega$, $n=\dim_{\mathbf C}X$ and $h^{1,1}=1$. Then $n>0$ and each component contributes a nonzero Kähler class by positivity of $\int\Omega^n$, so $X$ is connected. By Theorem V.5.1,
$$
H^{1,1}(X)\cap H^2(X,\mathbf R)=\mathbf R[\Omega],
\qquad b_2=1+2h^{2,0}.
$$
Thus a Hodge metric exists exactly when this line contains a nonzero rational class. Indeed, any Hodge form gives such a class, nonzero by positivity of its top power. Conversely, clear denominators and choose the sign to obtain an integral class $t[\Omega]$ with $t>0$ real. Then $t\Omega$ is a Hodge form. This works if $h^{2,0}=0$ since the integral lattice then has rank one, or if $c_1(X)\ne0$ in real cohomology since it is the integral first Chern class of the holomorphic bundle $\det T^{1,0}X$, represented by a Chern form of type $(1,1)$.

More explicitly, on a basis of $H_2(X,\mathbf Z)$ modulo torsion let the periods be $p_1,\ldots,p_{b_2}$ with $p_1\ne0$. By the de Rham period pairing and the universal coefficient theorem, $t[\Omega]$ is integral exactly when all $tp_j$ are integers (torsion pairs to zero). Such a $t>0$ exists exactly when all $p_j/p_1$ are rational, by taking a common denominator divided by $|p_1|$. An integral basis change and its inverse preserve the subgroup $\sum_j\mathbf Z p_j$ of $\mathbf R$, so no basis change can supply missing commensurability.

**Reduction of the remaining compact case.** Suppose $c_1(X)=0$ in real cohomology and $h^{2,0}>0$. By Yau's Calabi–Yau theorem, on this compact Kähler manifold with vanishing real first Chern class there is a Ricci-flat Kähler metric $g$ in $[\Omega]$. Write $I$ for the complex structure and $\omega_I=g(I\,\cdot,\cdot)$ for its Kähler form. The Bochner principle on compact Ricci-flat Kähler manifolds makes every holomorphic two-form parallel.

Every parallel self-adjoint real endomorphism $S$ commuting with $I$ is scalar. Indeed, $\omega_I(S\,\cdot,\cdot)$ is then a parallel real $(1,1)$-form, hence harmonic. By uniqueness of harmonic representatives and the one-dimensionality above it is a constant multiple of $\omega_I$, which is nondegenerate. This applies also to Hermitian endomorphisms of $T^{1,0}X$ via the real identification $v\mapsto v^{1,0}$ when they are parallel.

For a nonzero holomorphic two-form $u$, let $U:T^{1,0}X\to(T^{1,0}X)^*$ be contraction with $u$. Thus $U^*U$ is a positive scalar times the identity and $U$ is invertible. Applying the same argument to $U+V$ and $U+iV$ for any other such map $V$ shows by polarization that $U^*V$ is scalar. Hence $V$ is proportional to $U$, giving $h^{2,0}=1$ and $b_2=3$.

In fact $g$ is hyperkähler. Define the parallel skew-adjoint real endomorphism $A$ by
$$
g(Av,w)=\operatorname{Re}u(v,w).
$$
Since $u(Iv,w)=u(v,Iw)=i u(v,w)$ and $I^*=-I$, we have $AI=-IA$. Hence $A^*A=-A^2$ commutes with $I$ and is scalar by the preceding argument. The scalar is positive since $\operatorname{Re}u=0$ would also give $\operatorname{Im}u(v,w)=-\operatorname{Re}u(Iv,w)=0$. Writing $-A^2=\lambda^2\mathrm{Id}$ with $\lambda>0$, we obtain a parallel orthogonal quaternionic triple $I,J=A/\lambda,K=IJ$. No simple connectivity or irreducibility has been assumed.

**Converse and open obstruction.** Suppose a compact connected Riemannian manifold $X$ with such a triple and $b_2=3$ exists. Its three Kähler forms $\omega_I,\omega_J,\omega_K$ are parallel and pointwise orthogonal by the quaternion relations, hence their classes form a basis of real second cohomology. For each unit vector $a\in\mathbf R^3$, put $I_a=a_1 I+a_2 J+a_3 K$. This is a parallel orthogonal almost complex structure, hence integrable by Newlander–Nirenberg (the torsion-free connection gives zero Nijenhuis tensor), with closed Kähler form $\omega_a=a_1\omega_I+a_2\omega_J+a_3\omega_K$. Completing $a$ to an oriented orthonormal frame $a,b,c$ gives $I_b I_a=-I_c$ and $I_c I_a=I_b$, so
$$
(\omega_b+i\omega_c)(I_a v,w)=i(\omega_b+i\omega_c)(v,w).
$$
This nonzero parallel $(2,0)$-form and its conjugate account for two dimensions of $H^2(X,\mathbf C)$. Thus $h^{1,1}=1$ and the real $(1,1)$ line is $\mathbf R[\omega_a]$. These lines range over all real lines in $H^2(X,\mathbf R)$, whereas the nonzero rational classes span only countably many. For any remaining line the resulting compact Kähler manifold admits **no** Hodge metric by the criterion above.

Consequently the compact assertion fails **if and only if** a compact connected hyperkähler manifold (in the triple sense above) with $b_2=3$ exists. In particular a proof of the assertion would rule out even the open case of an irreducible compact hyperkähler manifold with $b_2=3$. The rotation argument is conditional. It supplies no such manifold, and the compact assertion remains unresolved here.

**Scope.** Definition V.4.2 allows noncompact Kähler manifolds, although VI.1 introduces integrality for compact $X$. If one extends integrality by the same cohomological definition, even the proposed rescaling step can fail. Blow up $Y=(\mathbf C^*)^2$ at $(1,1)$, writing $\pi:X\to Y$ for the projection and $f:X\to\mathbf P^1$ for the resolved direction $[z-1:w-1]$. The graph closure embeds $X$ in $Y\times\mathbf P^1$. Here $h^{1,1}=1$ in Dolbeault cohomology. Indeed, for the exceptional curve $E$ with inclusion $i$ there is an exact sequence
$$
0\to\pi^*\Omega_Y^1\to\Omega_X^1\to i_*\Omega_E^1\to0.
$$
In blow-up coordinates $(s,t)\mapsto(s,st)$ the image is generated by $ds,s\,dt$, proving exactness in both charts. The first sheaf is trivial of rank two. To see that $H^q(X,\mathcal O_X)=0$ for $q>0$, put $P=Y\times\mathbf P^1$ and write $\mathcal O_P(k)$ for the pullback from $\mathbf P^1$. The graph equation $(z-1)v-(w-1)u=0$ in coordinates $[u:v]$ gives
$$
0\to\mathcal O_P(-1)\to\mathcal O_P\to\mathcal O_X\to0
$$
with the last sheaf pushed forward to $P$. For the proper projection $P\to Y$ these line bundles are flat over the base and their fiber cohomology dimensions are constant. By Grauert's cohomology and base change theorem the direct images in each degree are locally free with those fiber dimensions. On $\mathbf P^1$ both bundles have vanishing higher cohomology and $\mathcal O(-1)$ has no sections. Thus Leray and Cartan's theorem B on the Stein base $Y$ give vanishing in all degrees for $\mathcal O_P(-1)$ and all positive degrees for $\mathcal O_P$, proving the claim. The differential sequence now gives $H^1(X,\Omega_X^1)\cong H^1(E,\Omega_E^1)\cong\mathbf C$, the last by Serre duality on $E\simeq\mathbf P^1$.

Put $\alpha=dz/z,\ \beta=dw/w$. For sufficiently large $M$ the form
$$
\eta=M i(\alpha\wedge\bar\alpha+\beta\wedge\bar\beta)
+\frac{\sqrt2}{4\pi^2}\operatorname{Re}(\alpha\wedge\bar\beta)
$$
is Kähler by constant matrix positivity in this closed coframe. Then $\pi^*\eta+f^*\omega_{FS}$, with Fubini–Study area one, is Kähler by the embedding. Its period on $E$ is one and on the lifted product torus $|z|=|w|=2$ it is $\sqrt2$ plus an integer, by angular parametrization and integrality of $\omega_{FS}$. No positive scaling works. Omitting the mixed term gives an integral Kähler form since the diagonal terms are exact ($\alpha=d\log|z|+i\,d\arg z$ and similarly for $\beta$). Thus this refutes only the rescaling claim. The unrestricted existence assertion also remains unresolved here.
