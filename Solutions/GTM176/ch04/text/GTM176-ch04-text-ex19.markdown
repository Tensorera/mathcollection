# GTM176 · Exercise 4.19

- **Statement:** [ch04-s05-covariant-derivatives-of-tensor-fields.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s05-covariant-derivatives-of-tensor-fields.tex)
- **Status:** Solved

By definition the components of $\nabla F$ are

```math
F^{i_1\dots i_k}_{j_1\dots j_l;m}=\nabla F(\varepsilon^{i_1},\dots,\varepsilon^{i_k},E_{j_1},\dots,E_{j_l},E_m)=(\nabla_{E_m}F)(\varepsilon^{i_1},\dots,E_{j_l}),
```

i.e. the components of $\nabla_{E_m}F$. By Proposition 4.16(b) with $X=E_m$ (so $X^p=\delta^p_m$) they are

```math
E_m\big(F^{i_1\dots i_k}_{j_1\dots j_l}\big)+\sum_{s=1}^kF^{i_1\dots p\dots i_k}_{j_1\dots j_l}\Gamma^{i_s}_{mp}-\sum_{s=1}^lF^{i_1\dots i_k}_{j_1\dots p\dots j_l}\Gamma^p_{mj_s}.\qquad\blacksquare
```
