# GTM176 · Problem 8-33

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** (a): uniqueness fails for $\dim M\ge4$: the norm on simple bivectors does not determine the inner product, since quadratic forms like $\omega\mapsto\omega\wedge\omega$ on $\Lambda^2(\mathbb R^4)$ vanish on all $w\wedge x$. The condition should be $\langle w\wedge x,y\wedge z\rangle=\langle w,y\rangle\langle x,z\rangle-\langle w,z\rangle\langle x,y\rangle$. (d): with $\widetilde y=J\widetilde w$, $\widetilde z=J\widetilde x$ the printed expression is $4\gt 0$ and proves nothing; one has to take $w\wedge x-y\wedge z$, for which it is $0$

**(a)** *Existence and uniqueness for the corrected condition.* As in Problem 2-16 (with vectors in place of covectors and $k=2$) there is a unique smooth fiber metric on $\Lambda^2(TM)$ with

```math
\langle w\wedge x,y\wedge z\rangle=\det\begin{pmatrix}\langle w,y\rangle&\langle w,z\rangle\\\langle x,y\rangle&\langle x,z\rangle\end{pmatrix}.\qquad(1)
```

It satisfies $|w\wedge x|^2=|w|^2|x|^2-\langle w,x\rangle^2$. We use this metric below.

*Non-uniqueness for the printed condition.* Let $M=\mathbb R^4$ and let $Q(\omega,\eta)$ be defined by $\omega\wedge\eta=Q(\omega,\eta)\thinspace e_1\wedge e_2\wedge e_3\wedge e_4$, a symmetric bilinear form on $\Lambda^2(\mathbb R^4)$ with $Q(w\wedge x,w\wedge x)=0$ for all $w,x$. For small $|t|$, $\langle\cdot,\cdot\rangle+tQ$ is a positive definite inner product with the same norms of all $w\wedge x$, and $Q\neq0$. For $n\ge5$ use the same form in the first four coordinates. (For $n\le3$ every 2-vector is simple, and the norm determines the inner product by polarization, so there the printed statement is correct.)

**(b)** For fixed $y,z$ the right side of (8.30) is alternating in $w,x$, and for fixed $w,x$ in $y,z$. So there is a unique bilinear form $B$ on $\Lambda^2(T_pM)$ with $B(w\wedge x,y\wedge z)=-Rm(w,x,y,z)$, and a unique endomorphism $\mathcal R$ with $\langle\mathcal R\omega,\eta\rangle=B(\omega,\eta)$, since the products $w\wedge x$ span $\Lambda^2$ and the inner product is nondegenerate. It is smooth, because its matrix in a smooth frame is smooth. ($\mathcal R$ is self-adjoint by the pair symmetry of $Rm$.)

**(c)** For orthonormal $w,x$: $\langle\mathcal R(w\wedge x),w\wedge x\rangle=-Rm(w,x,w,x)=Rm(w,x,x,w)=\sec(w,x)$. So if $\mathcal R$ is positive (negative) definite, all sectional curvatures are positive (negative).

**(d)** Let $w,x,y,z$ be orthonormal with $\widetilde y=J\widetilde w$, $\widetilde z=J\widetilde x$; so $\langle\widetilde w,J\widetilde x\rangle=\langle w,z\rangle=0$. For $\epsilon=\pm1$, by (8.30) and pair symmetry,

```math
\langle\mathcal R(w\wedge x+\epsilon\,y\wedge z),w\wedge x+\epsilon\,y\wedge z\rangle=\sec(w,x)+\sec(y,z)-2\epsilon\,Rm(w,x,y,z).
```

By Problem 8-13(d) $\sec(w,x)=1$ and $\sec(y,z)=1+3\langle J\widetilde w,JJ\widetilde x\rangle^2=1+3\langle\widetilde w,J\widetilde x\rangle^2=1$. In the formula of Problem 8-13(c) for $Rm(w,x,y,z)$: $\langle w,z\rangle=\langle x,y\rangle=\langle w,y\rangle=\langle x,z\rangle=0$, $\langle\widetilde w,J\widetilde x\rangle=0$, $\langle\widetilde w,J\widetilde y\rangle=\langle\widetilde w,-\widetilde w\rangle=-1$, $\langle\widetilde x,J\widetilde z\rangle=-1$, $\langle\widetilde w,J\widetilde z\rangle=\langle\widetilde w,-\widetilde x\rangle=0$. So $Rm(w,x,y,z)=-(-1)(-1)=-1$. Hence the expression is

```math
2+2\epsilon=\begin{cases}4,&\epsilon=+1,\\0,&\epsilon=-1.\end{cases}
```

So for $\omega=w\wedge x-y\wedge z\neq0$, $\langle\mathcal R\omega,\omega\rangle=0$. So $\mathcal R$ is not positive definite, although all sectional curvatures of $\mathbb{CP}^2$ are between $1$ and $4$, hence positive. The converse of (c) is false. $\blacksquare$
