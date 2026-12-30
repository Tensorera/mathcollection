# GTM039 · 1.1.D

- **Statement:** [ch01-s01-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s01-ex01-exercises.tex)
- **Status:** Solved

**a.** Sums, products and scalar multiples of functions in $A$ are in $A$, the constant $1$ is a unit, and $\Vert fg\Vert \le\Vert f\Vert \Vert g\Vert$, $\Vert 1\Vert =1$. If $(f_n)$ is a Cauchy sequence, it converges uniformly on $D$ to a continuous function $f$, which is analytic in the interior, as a locally uniform limit of analytic functions. So $A$ is complete.

**b.** If $f\in A$, then $f^\ast (z)=\overline{f(\bar z)}$ is continuous on $D$. It is analytic inside: if $f(z)=\sum a_nz^n$ for $|z|\lt 1$, then $f^\ast (z)=\sum\bar a_nz^n$. Clearly $f^{\ast \ast }=f$, $(\lambda f+g)^\ast =\bar\lambda f^\ast +g^\ast$, and $(fg)^\ast =f^\ast g^\ast =g^\ast f^\ast$. As $z\mapsto\bar z$ maps $D$ onto $D$, $\Vert f^\ast \Vert =\sup_z|f(\bar z)|=\Vert f\Vert$.

**c.** Let $\omega(f)=f(i)$, a complex homomorphism. For $f(z)=z$ we have $f^\ast =f$, so $\omega(f^\ast )=i$, but $\overline{\omega(f)}=-i$. (So $A$ is not a $C^\ast$-algebra: in a commutative $C^\ast$-algebra every complex homomorphism preserves the involution.) $\blacksquare$
