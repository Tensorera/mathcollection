# GTM176 · Exercise 2.42

- **Statement:** [ch02-s15-the-volume-form-and-integration.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s15-the-volume-form-and-integration.tex)
- **Status:** Solved

Let $(E_1,\dots,E_n)$ be an oriented orthonormal basis of $T_pM$. Since $\varphi$ is an isometry, $(d\varphi E_i)$ is an orthonormal basis of $T_{\varphi(p)}\widetilde M$, and it is oriented because $\varphi$ preserves orientation. So

```math
(\varphi^*dV_{\widetilde g})(E_1,\dots,E_n)=dV_{\widetilde g}(d\varphi E_1,\dots,d\varphi E_n)=1=dV_g(E_1,\dots,E_n)
```

by Proposition 2.41(b). An $n$-form at a point is determined by its value on one basis, so $\varphi^\ast dV_{\widetilde g}=dV_g$. $\blacksquare$
