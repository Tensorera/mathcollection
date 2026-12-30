# GTM176 · Exercise A.30

- **Statement:** [ch12-s12-submanifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s12-submanifolds.tex)
- **Status:** Solved

$\Phi$ is a local defining function: $M\cap U=\Phi^{-1}(c)$ for some constant $c$ (usually $0$), and $d\Phi_p\neq0$. Choose smooth coordinates $(y^1,\dots,y^m)$ near $p$ with $\partial\Phi/\partial y^m(p)\ne0$ (reorder the coordinates). By the inverse function theorem $(x^1,\dots,x^m)=(y^1,\dots,y^{m-1},\Phi)$ are smooth coordinates near $p$, in which $M$ is the slice $x^m=c$.

In these coordinates the function $(x^1,\dots,x^{m-1})\mapsto f(x^1,\dots,x^{m-1},c)$ has a local extremum at $p$, so $\frac{\partial f}{\partial x^i}(p)=0$ for $i\lt m$. So

```math
df_p=\frac{\partial f}{\partial x^m}(p)\,dx^m|_p=\lambda\,d\Phi_p,\qquad\lambda=\frac{\partial f}{\partial x^m}(p).\qquad\blacksquare
```
