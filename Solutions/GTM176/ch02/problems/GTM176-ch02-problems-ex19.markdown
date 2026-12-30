# GTM176 · Problem 2-19

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** We need $dx^i\wedge\ast dx^i=dx^1\wedge\dots\wedge dx^n$. Moving $dx^i$ from the first to the $i$-th place gives the sign $(-1)^{i-1}$. So

```math
*dx^i=(-1)^{i-1}dx^1\wedge\dots\wedge\widehat{dx^i}\wedge\dots\wedge dx^n .
```

**(b)** For $n=4$:

```math
\begin{aligned}*(dx^1\wedge dx^2)&=dx^3\wedge dx^4,&*(dx^3\wedge dx^4)&=dx^1\wedge dx^2,\\*(dx^1\wedge dx^3)&=-dx^2\wedge dx^4,&*(dx^2\wedge dx^4)&=-dx^1\wedge dx^3,\\*(dx^1\wedge dx^4)&=dx^2\wedge dx^3,&*(dx^2\wedge dx^3)&=dx^1\wedge dx^4 .\end{aligned}
```

Check: $dx^1\wedge dx^3\wedge(-dx^2\wedge dx^4)=dx^1\wedge dx^2\wedge dx^3\wedge dx^4$, etc. For $i\gt j$ use $dx^i\wedge dx^j=-dx^j\wedge dx^i$. $\blacksquare$
