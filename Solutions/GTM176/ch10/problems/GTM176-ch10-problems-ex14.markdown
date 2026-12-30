# GTM176 · Problem 10-14

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** (b) is correct only if $P$ is a hypersurface: in general the condition is $J(a)\in T_{\gamma(a)}P$ and $D_tJ(a)+W_{\gamma'(a)}(J(a))\perp T_{\gamma(a)}P$. For $P=\lbrace p\rbrace$ the transverse fields are all Jacobi fields with $J(a)=0$, while the printed condition gives only $J=0$, which contradicts (c). In (c) $\gamma$ is not constant
- **Check:** (c) is proved from the corrected condition

Let $p=\gamma(a)$, $\nu_0=\gamma'(a)\in N_pP$, $k=\dim P$, and $W=W_{\nu_0}$, so $\langle Wx,y\rangle=\langle\mathrm{II}(x,y),\nu_0\rangle$. By the Weingarten equation, for a normal field $\nu$ along a curve $c$ in $P$, the component of $D_s\nu$ tangent to $P$ is $-W_\nu(c')$.

**(a)** On a compact interval $K\subseteq I$ containing $a$ ($\gamma$ extends to a slightly larger open interval), let $\Gamma(s,t)=\gamma(a+(1+s)(t-a))$ for small $s$. Each $\Gamma_s$ is a geodesic starting at $t=a$ at $p$ with velocity $(1+s)\nu_0\perp T_pP$. The variation field is $(t-a)\gamma'(t)$.

**(b) Claim.** *A Jacobi field $J$ along $\gamma$ is transverse to $P$ if and only if*

```math
J(a)\in T_pP,\qquad D_tJ(a)+W(J(a))\in N_pP.\qquad(*)
```

*Necessity.* Let $J$ be the variation field of $\Gamma$, where all $\Gamma_s$ are geodesics with $c(s)=\Gamma(s,a)\in P$, $\nu(s)=\partial_t\Gamma(s,a)\perp T_{c(s)}P$. $J(a)=c'(0)\in T_pP$, and $D_tJ(a)=D_t\partial_s\Gamma=D_s\partial_t\Gamma=D_s\nu(0)$, whose component tangent to $P$ is $-W(c'(0))=-W(J(a))$.

*Sufficiency.* Let $J$ satisfy $(\ast )$, $x=J(a)$, $D_tJ(a)=-Wx+\eta$ with $\eta\in N_pP$. Let $c$ be a curve in $P$ with $c(0)=p$, $c'(0)=x$, let $\nu_1(s)$, $\eta(s)$ be the parallel transports of $\nu_0$, $\eta$ along $c$ with respect to the normal connection $\nabla^\perp$, and $\nu(s)=\nu_1(s)+s\eta(s)$. $D_s\nu(0)=-Wx+\eta$. For a compact $K\subseteq I$ and small $s$ the map $\Gamma(s,t)=\exp_{c(s)}((t-a)\nu(s))$ is defined for $t\in K$; it is a variation of $\gamma$ through geodesics meeting $P$ orthogonally at $t=a$. Its variation field is a Jacobi field with value $x$ and derivative $D_s\nu(0)$ at $a$, so it is $J$.

*Hypersurfaces.* Let $k=n-1$, $\gamma$ nonconstant, $J$ normal. Then $J(a)\in\nu_0^\perp=T_pP$ automatically. $N_pP$ is spanned by $\nu_0$, and $D_tJ(a)\perp\nu_0$, $W(J(a))\in T_pP$. So $(\ast )$ is equivalent to $D_tJ(a)=-W(J(a))$, the printed condition.

**(c)** By $(\ast )$ the transverse Jacobi fields are those with $(J(a),D_tJ(a))=(x,-Wx+\eta)$, $x\in T_pP$, $\eta\in N_pP$ arbitrary. This is a linear subspace of $\mathfrak J(\gamma)$ of dimension $k+(n-k)=n$. $J$ is normal if and only if $J(a)$ and $D_tJ(a)$ are orthogonal to $\nu_0$ (Proposition 10.7); $x\perp\nu_0$, $Wx\perp\nu_0$, so the condition is $\langle\eta,\nu_0\rangle=0$, one nontrivial linear condition as $\nu_0\neq0$. So the normal ones form a subspace of dimension $n-1$. $\blacksquare$
