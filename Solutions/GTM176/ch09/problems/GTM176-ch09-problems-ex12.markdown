# GTM176 · Problem 9-12

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the normals have to be related: the statement holds for the normals $N=(-y',x')$, $\widetilde N=(-\widetilde y',\widetilde x')$ and congruences by orientation-preserving isometries of $\mathbb R^2$ (if arbitrary unit normal fields are allowed, $\gamma=\widetilde\gamma$, $\widetilde N=-N$ has $\kappa_{\widetilde N}=-\kappa_N$; and a curve and its mirror image have opposite signed curvatures with respect to $N=(-y',x')$)

Let $J(x,y)=(-y,x)$, the rotation by $\frac\pi2$, $N=J\gamma'$.

$|\gamma'|=1$ gives $\langle\gamma'',\gamma'\rangle=0$, so $\gamma''$ is a multiple of $N$, and by the definition of the signed curvature $\gamma''=\kappa_NN=\kappa_NJ\gamma'$. In complex notation, $\gamma''=i\kappa_N\gamma'$.

**Necessity.** Let $\widetilde\gamma=A\gamma+b$ with a rotation $A$. $AJ=JA$, so $\widetilde\gamma''=A\gamma''=\kappa_NAJ\gamma'=\kappa_NJ\widetilde\gamma'$ and $\kappa_{\widetilde N}=\kappa_N$.

**Sufficiency.** Let $\kappa_N=\kappa_{\widetilde N}=\kappa$. Choose the rotation $A$ with $A\gamma'(a)=\widetilde\gamma'(a)$ and $b=\widetilde\gamma(a)-A\gamma(a)$. Then $\sigma=A\gamma+b$ and $\widetilde\gamma$ both satisfy the linear second-order ODE $c''=\kappa Jc'$ with the same initial position and velocity at $a$. By uniqueness $\widetilde\gamma=A\gamma+b$, a congruence preserving the direction of the parametrization.

*General unit normals.* If $N$ and $\widetilde N$ are arbitrary, the statement becomes: $\kappa_N=\kappa_{\widetilde N}$ if and only if there is an isometry $F$ of the plane with $F\circ\gamma=\widetilde\gamma$ and $dF(N)=\widetilde N$ (when $N=J\gamma'$, $\widetilde N=-J\widetilde\gamma'$, compose with a reflection). $\blacksquare$
