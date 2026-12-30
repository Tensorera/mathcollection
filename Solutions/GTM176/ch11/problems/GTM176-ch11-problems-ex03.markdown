# GTM176 · Problem 11-3

- **Statement:** [ch11-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch11-s03-ex01-problems.tex)
- **Status:** Solved

$F$ is a unit field whose integral curves are geodesics, so $\nabla_FF=0$. Let $W$ be a smooth vector field on $U$. On the one hand

```math
\nabla_F\nabla_WF=\nabla_F(\mathcal H_fW)=(\nabla_F\mathcal H_f)W+\mathcal H_f(\nabla_FW).
```

On the other hand, with $[F,W]=\nabla_FW-\nabla_WF=\nabla_FW-\mathcal H_fW$,

```math
\nabla_F\nabla_WF=\nabla_W\nabla_FF+\nabla_{[F,W]}F+R(F,W)F=0+\mathcal H_f(\nabla_FW)-\mathcal H_f^2W-R(W,F)F .
```

So $(\nabla_F\mathcal H_f)W+\mathcal H_f^2W+R(W,F)F=0$. Along an integral curve $\gamma$, $F=\gamma'$, $\nabla_F\mathcal H_f=D_t\mathcal H_f$, and this is (11.34). $\blacksquare$
