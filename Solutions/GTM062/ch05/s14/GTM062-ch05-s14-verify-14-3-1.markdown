# 14.3.1. Theorem.

**Label:** 14.3.1. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss03-subgroups.tex#L16)

**Status:** Solved

Write $\bar g=g\phi$ and $s(t,x)=tx\overline{tx}^{-1}$. Since $Htx=H\overline{tx}$, this element belongs to $H$. With $r=\overline{tx}$ we have $Hrx^{-1}=Ht$, so $\overline{rx^{-1}}=t$ and

$$s(t,x)^{-1}=rx^{-1}t^{-1}=rx^{-1}\overline{rx^{-1}}^{-1}.$$

For $u=x_1^{\varepsilon_1}\cdots x_m^{\varepsilon_m}\in H$ put $p_0=1$, $p_i=x_1^{\varepsilon_1}\cdots x_i^{\varepsilon_i}$ and $t_i=\bar p_i$. Then $t_0=t_m=1$ and $t_i=\overline{t_{i-1}x_i^{\varepsilon_i}}$. Telescoping gives

$$u=\prod_{i=1}^m t_{i-1}x_i^{\varepsilon_i}t_i^{-1}.$$

A positive letter contributes $s(t_{i-1},x_i)$, and a negative one contributes $s(t_i,x_i)^{-1}$ by the inverse formula. This proves generation. The first exponent in the second expanded line of the source's rewriting calculation must remain $\varepsilon_1$ throughout, as in the telescoping formula.
