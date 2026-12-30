# GTM176 · Problem 12-9

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved

$M$ is complete, so $E$ is defined on all of $NP$.

**$E$ is a local diffeomorphism.** By Problem 10-20 $P$ has no focal points, i.e. $E$ has no critical values, hence no critical points. $\dim NP=\dim M$.

Let $\widetilde g=E^\ast g$, a Riemannian metric on $NP$, for which $E$ is a local isometry.

**$(NP,\widetilde g)$ is complete.** Let $\rho(x,v)=|v|$. *Claim: $|\rho(\xi)-\rho(\xi')|\le d_{\widetilde g}(\xi,\xi')$.* On $NP\setminus0$ let $\partial_\rho$ be the field with integral curves $t\mapsto(x,tv)$, $|v|=1$. $E$ takes these curves to unit-speed geodesics, so $|\partial_\rho|_ {\widetilde g}=1$. *It is orthogonal to the level sets of $\rho$:* let $(x(s),v(s))$ be a curve in $NP$ with $|v(s)|=1$, $\Gamma(s,t)=E(x(s),tv(s))$, $S=\partial_s\Gamma$, $T=\partial_t\Gamma$. $\partial_t\langle S,T\rangle=\langle D_sT,T\rangle=\frac12\partial_s|T|^2=0$, and at $t=0$ $\langle S,T\rangle=\langle x'(s),v(s)\rangle=0$. So $\langle S,T\rangle\equiv0$. So $\mathop{\mathrm{grad}}\rho=\partial_\rho$ is a unit vector, and the length of a curve is at least the variation of $\rho$ along it. (Along the zero section use continuity.)

Let $B\subseteq NP$ be bounded, contained in the $d_{\widetilde g}$-ball of radius $D$ around $(x_0,0)$. For $(x,v)\in B$, $|v|\le D$ by the claim; $d_g(E(x,v),x_0)\le D$, as $E$ does not increase distances, and $d_g(x,E(x,v))\le|v|\le D$. So $d_g(x,x_0)\le2D$. $P$ is closed in the complete manifold $M$, so $K=\lbrace x\in P:d_g(x,x_0)\le2D\rbrace$ is compact, also in the topology of $P$. So $B\subseteq\lbrace (x,v):x\in K,|v|\le D\rbrace$, a compact set. So closed bounded subsets of $NP$ are compact, and $(NP,\widetilde g)$ is complete (Problem 6-14).

**Conclusion.** $NP$ is connected, as $P$ is. By Theorem 6.23 $E$ is a Riemannian covering map. Let $\zeta:P\to NP$ be the zero section, a homotopy equivalence, $E\circ\zeta=\iota:P\hookrightarrow M$. So the image of $E_\ast :\pi_1(NP,\zeta(x))\to\pi_1(M,x)$ is the image of $\iota_\ast$, which is all of $\pi_1(M,x)$. The number of sheets of a covering by a connected space is the index of this subgroup, so $E$ is a one-sheeted covering, i.e. a diffeomorphism. $\blacksquare$
