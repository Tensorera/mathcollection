# GTM176 · Problem 3-15

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Write $q=\overline q^{(n,1)}$.

**(a)** The map $\iota:\mathbb S^{n-1}\to\mathbb R^{n,1}$, $\iota(\omega)=(\omega,1)$, is a smooth embedding with image $S$. $\iota^\ast q=\iota^\ast \big(\sum(d\xi^i)^2\big)-\iota^\ast (d\tau)^2=\mathring g-0$. So $S$ is a submanifold and $\iota:(\mathbb S^{n-1},\mathring g)\to(S,g)$ is an isometry.

**(b)** Let $p\in S$ and $A\in O^+(n,1)$. $p$ is a nonzero null vector with $\tau(p)=1\gt 0$. $Ap$ is nonzero and $q(Ap,Ap)=q(p,p)=0$. So $\tau(Ap)\neq0$ (otherwise $|\xi|^2=\tau^2=0$ and $Ap=0$). *$\tau(Ap)\gt 0$:* $A$ takes the sheet $\lbrace q=-1,\tau\gt 0\rbrace$ to itself, hence also the open cone $\lbrace q\lt 0,\tau\gt 0\rbrace$, and by continuity its closure, which contains $p$, to itself. So $\tau(Ap)\ge0$. The line $A\langle p\rangle$ consists of the points $cAp$, and $cAp\in S$ requires $c\thinspace \tau(Ap)=1$; for this $c$, $q(cAp,cAp)=0$ and $\tau=1$, so $cAp\in S$. So

```math
A\cdot p=\frac{Ap}{\tau(Ap)} .
```

*Action:* $B\langle A\cdot p\rangle=BA\langle p\rangle$, so $B\cdot(A\cdot p)=(BA)\cdot p$. *Smooth* by the formula. *Transitive:* for $Q\in O(n)$, $\begin{pmatrix}Q&0\cr 0&1\end{pmatrix}\in O^+(n,1)$ acts on $S\cong\mathbb S^{n-1}$ as $Q$, and $O(n)$ acts transitively on $\mathbb S^{n-1}$.

**(c)** Let $F(p)=A\cdot p=h(p)Ap$, $h=1/\tau(Ap)\gt 0$. For $v\in T_pS$, $dF_p(v)=dh(v)\thinspace Ap+h\thinspace Av$. As $q(Ap,Ap)=0$ and $q(Ap,Av)=q(p,v)=0$ (differentiate $q(p,p)=0$ along $S$),

```math
g(dF(v),dF(v))=h^2q(Av,Av)=h(p)^2q(v,v)=h(p)^2g(v,v).
```

So $F^\ast g=h^2g$. $F$ is a diffeomorphism, with inverse the action of $A^{-1}$. So $O^+(n,1)$ acts by conformal diffeomorphisms. $\blacksquare$
