# GTM176 · Exercise 7.7

- **Statement:** [ch07-s02-the-curvature-tensor.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s02-the-curvature-tensor.tex)
- **Status:** Solved

The question is local, so we may assume that $\varphi:M\to\widetilde M$ is an isometry (restrict to small open sets). By naturality of the Levi-Civita connection $\varphi_\ast (\nabla_XY)=\widetilde\nabla_{\varphi_\ast X}(\varphi_\ast Y)$, and $\varphi_\ast [X,Y]=[\varphi_\ast X,\varphi_\ast Y]$. So

```math
\widetilde R(\varphi_*X,\varphi_*Y)\varphi_*Z=\varphi_*\big(\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z\big)=\varphi_*(R(X,Y)Z).
```

Therefore, since $\varphi$ preserves scalar products,

```math
(\varphi^*\widetilde{Rm})(X,Y,Z,W)=\langle\widetilde R(\varphi_*X,\varphi_*Y)\varphi_*Z,\varphi_*W\rangle=\langle R(X,Y)Z,W\rangle=Rm(X,Y,Z,W).\qquad\blacksquare
```
