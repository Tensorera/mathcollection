# GTM176 · Exercise 4.20

- **Statement:** [ch04-s05-covariant-derivatives-of-tensor-fields.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s05-covariant-derivatives-of-tensor-fields.tex)
- **Status:** Solved

By Proposition 4.15, $\nabla_X(F\otimes G)=(\nabla_XF)\otimes G+F\otimes(\nabla_XG)$. The component of $\nabla(F\otimes G)$ with last lower index $m$ is the corresponding component of $\nabla_{E_m}(F\otimes G)$. The components of a tensor product are the products of components, so

```math
(\nabla(F\otimes G))^{i_1\dots i_kp_1\dots p_r}_{j_1\dots j_lq_1\dots q_s;m}=(\nabla_{E_m}F)^{i_1\dots i_k}_{j_1\dots j_l}G^{p_1\dots p_r}_{q_1\dots q_s}+F^{i_1\dots i_k}_{j_1\dots j_l}(\nabla_{E_m}G)^{p_1\dots p_r}_{q_1\dots q_s},
```

and $(\nabla_{E_m}F)^{\dots}_ {\dots}=F^{\dots}_ {\dots;m}$. $\blacksquare$
