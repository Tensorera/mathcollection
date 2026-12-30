# GTM176 · Exercise 10.6

- **Statement:** [ch10-s01-the-jacobi-equation.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s01-the-jacobi-equation.tex)
- **Status:** Solved

$\varphi$ is a local isometry, so locally an isometry, and by naturality of the Levi-Civita connection (Proposition 5.13) covariant derivatives along curves correspond: $d\varphi(D_tV)=\widetilde D_t(d\varphi V)$ for $V\in\mathfrak X(\gamma)$. The curvature endomorphism is also natural (Exercise 7.7): $d\varphi(R(x,y)z)=\widetilde R(d\varphi x,d\varphi y)d\varphi z$. $\widetilde\gamma'=d\varphi(\gamma')$. So

```math
\widetilde D_t^2\widetilde J+\widetilde R(\widetilde J,\widetilde\gamma')\widetilde\gamma'=d\varphi\big(D_t^2J+R(J,\gamma')\gamma'\big).
```

$d\varphi_{\gamma(t)}$ is injective, so one side vanishes if and only if the other does. $\blacksquare$
