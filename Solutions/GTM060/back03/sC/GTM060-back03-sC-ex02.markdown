# GTM060 · App. 3 C, 2

- **Statement:** [back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex)
- **Status:** Solved

Take $z=(w_0,w_1,\dots,w_n)$ with $w_0=1$. A tangent vector is represented by $\xi=(dw_0(\zeta),dw_1(\zeta),\dots,dw_n(\zeta))$ with $dw_0=0$. By formula (3)

```math
\langle\zeta_1,\zeta_2\rangle=\frac{\sum_ka_k\bar b_k\sum_lw_l\bar w_l-\sum_ka_k\bar w_k\sum_lw_l\bar b_l}{(\sum|w_k|^2)^2},\qquad a_k=dw_k(\zeta_1),\ b_k=dw_k(\zeta_2).
```

By Lagrange's identity the numerator is

```math
\sum_{k,l}\big(a_k\bar b_kw_l\bar w_l-a_k\bar w_kw_l\bar b_l\big)=\sum_{k<l}(w_ka_l-w_la_k)\,\overline{(w_kb_l-w_lb_k)}.
```

(Expanding the right side: $\sum_{k\lt l}\big(|w_k|^2a_l\bar b_l+|w_l|^2a_k\bar b_k-w_k\bar w_la_l\bar b_k-w_l\bar w_ka_k\bar b_l\big)$, which is the left side; the terms with $k=l$ on the left cancel.)

Let $\theta_{kl}=w_kdw_l-w_ldw_k$, a complex 1-form. Then $\langle\zeta_1,\zeta_2\rangle=\dfrac{\sum_{k\lt l}\theta_{kl}(\zeta_1)\overline{\theta_{kl}(\zeta_2)}}{(\sum|w_k|^2)^2}$. For a hermitian form $h$, $-\mathop{\mathrm{Im}}h(\zeta_1,\zeta_2)=\frac i2\big(h(\zeta_1,\zeta_2)-h(\zeta_2,\zeta_1)\big)$, and

```math
\theta(\zeta_1)\overline{\theta(\zeta_2)}-\theta(\zeta_2)\overline{\theta(\zeta_1)}=(\theta\wedge\bar\theta)(\zeta_1,\zeta_2).
```

So

```math
\Omega=-\frac1\pi\mathop{\mathrm{Im}}\langle\cdot,\cdot\rangle=\frac i{2\pi}\,\frac{\sum_{0\le k<l\le n}(w_kdw_l-w_ldw_k)\wedge(\bar w_kd\bar w_l-\bar w_ld\bar w_k)}{\big(\sum_{k=0}^nw_k\bar w_k\big)^2}.
```

For $n=1$: $\theta_{01}=dw$, and $\frac i{2\pi}dw\wedge d\bar w=\frac1\pi dx\wedge dy$, in agreement with Problem 1. $\blacksquare$
