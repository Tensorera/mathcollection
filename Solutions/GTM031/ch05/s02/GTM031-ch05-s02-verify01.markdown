# Chapter V, §2, verification of bilinearity of the form defined by a matrix

**Label:** Chapter V, §2, verification of bilinearity of the form defined by a matrix

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch05-bilinear-forms-cont02.tex#L96)

**Status:** Solved

Write $x=\sum_i\xi_i e_i$ and $y'=\sum_j f'_j\eta_j$. Unique coordinates make $g(x,y')=\sum_{i,j}\xi_i\beta_{ij}\eta_j$ well defined. If $z,w'$ have coordinates $\zeta_i,\omega_j$, then

```math
\begin{aligned}
 g(ax+bz,y')&=\sum_{i,j}(a\xi_i+b\zeta_i)\beta_{ij}\eta_j=a g(x,y')+b g(z,y'),\\
 g(x,y'c+w'd)&=\sum_{i,j}\xi_i\beta_{ij}(\eta_jc+\omega_jd)=g(x,y')c+g(x,w')d.
\end{aligned}
```

Hence the form is bilinear over the division ring. Substitution of the coordinate basis vectors gives $g(e_i,f'_j)=\beta_{ij}$, so the prescribed matrix is recovered. Conversely bilinearity forces this coordinate formula, establishing uniqueness.
