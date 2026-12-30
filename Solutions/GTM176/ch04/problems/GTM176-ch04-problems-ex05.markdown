# GTM176 · Problem 4-5

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

**(a)** By (4.12), $(\nabla_X\omega)(Y)=X(\omega(Y))-\omega(\nabla_XY)$. With $Y=E_k$, $\omega(E_k)=\omega_k$ and $\nabla_XE_k=X^j\Gamma_{jk}^iE_i$: $(\nabla_X\omega)_ k=X(\omega_k)-X^j\omega_i\Gamma^i_{jk}$.

**(b)** By (4.13)

```math
\begin{aligned}(\nabla_XF)(\varepsilon^{i_1},\dots,\varepsilon^{i_k},E_{j_1},\dots,E_{j_l})&=X\big(F(\varepsilon^{i_1},\dots,E_{j_l})\big)-\sum_{s=1}^kF(\varepsilon^{i_1},\dots,\nabla_X\varepsilon^{i_s},\dots,E_{j_l})\\&\quad-\sum_{s=1}^lF(\varepsilon^{i_1},\dots,\nabla_XE_{j_s},\dots,E_{j_l}).\end{aligned}
```

By (a) applied to $\omega=\varepsilon^{i_s}$ (components $\delta^{i_s}_ i$), $\nabla_X\varepsilon^{i_s}=-X^m\Gamma^{i_s}_ {mp}\varepsilon^p$; and $\nabla_XE_{j_s}=X^m\Gamma^p_{mj_s}E_p$. So the right side is

```math
X\big(F^{i_1\dots i_k}_{j_1\dots j_l}\big)+\sum_{s=1}^kX^mF^{i_1\dots p\dots i_k}_{j_1\dots j_l}\Gamma^{i_s}_{mp}-\sum_{s=1}^lX^mF^{i_1\dots i_k}_{j_1\dots p\dots j_l}\Gamma^p_{mj_s}.\qquad\blacksquare
```
