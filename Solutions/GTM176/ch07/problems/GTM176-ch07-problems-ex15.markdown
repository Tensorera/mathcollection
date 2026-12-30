# GTM176 · Problem 7-15

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

**(a)** Near $p$ there is an orthonormal frame $(F_1,F_2)$ with $g(F_1,F_1)=1$, $g(F_2,F_2)=-1$, $g(F_1,F_2)=0$. Put $E_1=F_1+F_2$, $E_2=F_1-F_2$. Then $g(E_1,E_1)=1-1=0=g(E_2,E_2)$ and $g(E_1,E_2)=2$, and $(E_1,E_2)$ is a frame.

**(b)** By the canonical form for a nonvanishing vector field there are coordinates $(t,u)$ near $p$ with $E_1=\partial/\partial t$ and coordinates $(v,w)$ with $E_2=\partial/\partial v$. So $E_1u=0$, $du\ne0$, and $E_2w=0$, $dw\neq0$. $du$ and $dw$ are independent: $\ker du=\mathop{\mathrm{span}}E_1$, $\ker dw=\mathop{\mathrm{span}}E_2$. So $(u,w)$ are coordinates near $p$. In these coordinates $E_1$ is a multiple of $\partial/\partial w$ and $E_2$ of $\partial/\partial u$ (since $E_1u=0$, $E_2w=0$), so $\partial_u,\partial_w$ are null vectors, and $g=2h\thinspace du\thinspace dw$ with $h=g(\partial_u,\partial_w)\neq0$. Replacing $w$ by $-w$ if necessary, $h\gt 0$ near $p$.

Let $x=u+w$, $y=u-w$. $dx^2-dy^2=4\thinspace du\thinspace dw=\frac2h\thinspace g$. So the statement holds with $f=2/h\gt 0$.

**(c)** By (b) $g=f^{-1}(dx^2-dy^2)$ near each point, i.e. $g$ is conformal to the flat pseudo-Euclidean metric of $\mathbb R^{1,1}$. So $(M,g)$ is locally conformally flat. $\blacksquare$
