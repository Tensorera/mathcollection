# GTM176 · Problem 2-2

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

With $y=0$: $|F(x)|=|x|$. For all $x,y$, from $|F(x)-F(y)|^2=|x-y|^2$,

```math
|F(x)|^2-2\langle F(x),F(y)\rangle+|F(y)|^2=|x|^2-2\langle x,y\rangle+|y|^2,
```

so $\langle F(x),F(y)\rangle=\langle x,y\rangle$.

**Linearity.** Let $(e_i)$ be an orthonormal basis of $V$. Then $(F(e_i))$ is an orthonormal set of $\dim V=\dim W$ vectors in $W$, so a basis. For any $x$, $F(x)=\sum\langle F(x),F(e_i)\rangle F(e_i)=\sum_i\langle x,e_i\rangle F(e_i)$. The right side is linear in $x$.

So $F$ is linear, preserves inner products, and takes a basis to a basis: a linear isometry. $\blacksquare$
