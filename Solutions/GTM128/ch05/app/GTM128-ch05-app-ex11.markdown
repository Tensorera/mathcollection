# GTM128 · A.11

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved
- **Statement issue:** The wedge must not be a half-plane.

Let the wedge be $W=\lbrace sa+tb:s,t\gt 0\rbrace$ with linearly independent vectors $a,b\in\mathbb R^2$ along its sides (opening angle less than $\pi$), and $D_0=|\det(a,b)|$. Put

```math
P(D)=\frac1{D_0}(a\cdot\nabla)(b\cdot\nabla) .
```

With $x=sa+tb$, $dx=D_0\thinspace ds\thinspace dt$ and $\partial_s=a\cdot\nabla$, $\partial_t=b\cdot\nabla$:

```math
\langle P(D)f,\psi\rangle=\frac1{D_0}\int_W(a\cdot\nabla)(b\cdot\nabla)\psi\,dx=\int_0^\infty\int_0^\infty\partial_s\partial_t\psi(sa+tb)\,ds\,dt=\psi(0) .
```

So $P(D)f=\delta$.

If the opening angle is greater than $\pi$, the complement of $\overline W$ is a wedge $W'$ of angle less than $\pi$, and $f=1-\chi_{W'}$ almost everywhere. So $-P'(D)f=\delta$ with the operator $P'$ for $W'$.

For a half-plane there is no such operator: $f$ depends on one linear variable only, and so does $P(D)f$, which therefore cannot be $\delta$. $\square$
