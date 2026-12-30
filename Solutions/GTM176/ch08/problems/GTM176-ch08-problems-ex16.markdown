# GTM176 · Problem 8-16

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

As matrices $XY=Z=-YX$, $YZ=X=-ZY$, $ZX=Y=-XZ$, so $[X,Y]=2Z$, $[Y,Z]=2X$, $[Z,X]=2Y$. Let $E_1=X$, $E_2=Y$, $E_3=aZ$, an orthonormal frame of left-invariant fields:

```math
[E_1,E_2]=\tfrac2aE_3,\qquad[E_2,E_3]=2aE_1,\qquad[E_3,E_1]=2aE_2 .
```

By Koszul's formula, $2\langle\nabla_{E_i}E_j,E_k\rangle=\langle[E_i,E_j],E_k\rangle-\langle[E_j,E_k],E_i\rangle+\langle[E_k,E_i],E_j\rangle$. This gives

```math
\begin{aligned}\nabla_{E_1}E_2&=\tfrac1aE_3,&\nabla_{E_2}E_1&=-\tfrac1aE_3,&\nabla_{E_1}E_3&=-\tfrac1aE_2,&\nabla_{E_2}E_3&=\tfrac1aE_1,\\\nabla_{E_3}E_1&=\big(2a-\tfrac1a\big)E_2,&\nabla_{E_3}E_2&=-\big(2a-\tfrac1a\big)E_1,&\nabla_{E_i}E_i&=0 .\end{aligned}
```

(E.g. $2\langle\nabla_{E_1}E_2,E_3\rangle=\frac2a-2a+2a$; $2\langle\nabla_{E_3}E_1,E_2\rangle=2a-\frac2a+2a$.)

$\sec(E_1,E_2)=\langle\nabla_{E_1}\nabla_{E_2}E_2-\nabla_{E_2}\nabla_{E_1}E_2-\nabla_{[E_1,E_2]}E_2,E_1\rangle=0-\frac1a\cdot\frac1a+\frac2a\big(2a-\frac1a\big)=4-\frac3{a^2}$.

$\sec(E_1,E_3)=\langle\nabla_{E_1}\nabla_{E_3}E_3-\nabla_{E_3}\nabla_{E_1}E_3-\nabla_{[E_1,E_3]}E_3,E_1\rangle$. $\nabla_{E_3}\nabla_{E_1}E_3=-\frac1a\nabla_{E_3}E_2=\frac1a(2a-\frac1a)E_1$; $[E_1,E_3]=-2aE_2$, $\nabla_{[E_1,E_3]}E_3=-2a\cdot\frac1aE_1=-2E_1$. So it is $-2+\frac1{a^2}+2=\frac1{a^2}$. Similarly $\sec(E_2,E_3)=\frac1{a^2}$.

So

```math
\sec(X,Y)=4-\frac3{a^2},\qquad\sec(Y,Z)=\sec(Z,X)=\frac1{a^2}.
```

($a=1$: all equal to $1$, as for the unit sphere.)

**Homogeneous:** $g_a$ is left-invariant, and left translations are transitive. **Not isotropic for $a\ne1$:** $Rc(E_1,E_1)=4-\frac2{a^2}$ and $Rc(E_3,E_3)=\frac2{a^2}$. If $g_a$ were isotropic at some point, $Rc(v,v)$ would be the same for all unit vectors there, so $4-\frac2{a^2}=\frac2{a^2}$, $a^2=1$. $\blacksquare$
