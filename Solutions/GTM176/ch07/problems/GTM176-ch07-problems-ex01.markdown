# GTM176 · Problem 7-1

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

```math
\nabla_X\nabla_Y(fZ)=\nabla_X\big(f\nabla_YZ+(Yf)Z\big)=f\nabla_X\nabla_YZ+(Xf)\nabla_YZ+(Yf)\nabla_XZ+(XYf)Z .
```

Interchange $X$ and $Y$ and subtract; the terms $(Xf)\nabla_YZ+(Yf)\nabla_XZ$ are symmetric and cancel:

```math
\nabla_X\nabla_Y(fZ)-\nabla_Y\nabla_X(fZ)=f(\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ)+([X,Y]f)Z .
```

Also $\nabla_{[X,Y]}(fZ)=f\nabla_{[X,Y]}Z+([X,Y]f)Z$. So $R(X,Y)(fZ)=fR(X,Y)Z$. $\blacksquare$
