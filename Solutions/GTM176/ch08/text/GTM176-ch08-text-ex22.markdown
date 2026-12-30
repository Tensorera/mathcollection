# GTM176 · Exercise 8.22

- **Statement:** [ch08-s08-hypersurfaces-in-euclidean-space.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s08-hypersurfaces-in-euclidean-space.tex)
- **Status:** Solved

Let $c$ be a unit-speed parametrized circle with center $z$ and radius $R$ in a plane. It has the form

```math
c(t)=z+R\cos\Big(\frac{t-t_0}R\Big)e_1+R\sin\Big(\frac{t-t_0}R\Big)e_2
```

with orthonormal vectors $e_1,e_2$ (choose $e_1=(c(t_0)-z)/R$ and $e_2=c'(t_0)$). So

```math
c(t_0)=z+Re_1,\qquad c'(t_0)=e_2,\qquad c''(t_0)=-\tfrac1Re_1 .
```

If $c$ has the same position, velocity and acceleration as $\gamma$ at $t_0$, then $e_2=\gamma'(t_0)$, $R=1/|\gamma''(t_0)|$, $e_1=-R\gamma''(t_0)$ and $z=\gamma(t_0)-Re_1$. So $R,e_1,e_2,z$, and with them $c$, are determined by $\gamma$. $\blacksquare$
