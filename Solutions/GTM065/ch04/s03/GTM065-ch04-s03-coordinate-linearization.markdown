# Theorem 3.9 — linearization of the coordinate change

**Label:** Theorem 3.9 — linearization of the coordinate change

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L349)

Near the diagonal take pairs $(y,w)$ whose connecting segment lies in $U$. Define $H(y,w)=\int_0^1DF(w+t(y-w))dt$. The fundamental theorem of calculus gives $F(y)-F(w)=H(y,w)(y-w)$. The matrix depends smoothly on both arguments and $H(y,y)=DF(y)$ is invertible. Continuity of its determinant supplies an open diagonal neighborhood on which $H$ is invertible. No global convexity of $U$ is needed.

Choose a smooth cutoff equal to one near the relevant diagonal and supported in that neighborhood. On its support the substitution $\zeta=H(y,w)^t\xi$ changes the phase to $(y-w)\cdot\zeta$ and the integration density to $d\xi=|\det H(y,w)|^{-1}d\zeta$. The original substitution $z=F(w)$ contributes $|\det DF(w)|dw$. On the diagonal these determinant factors cancel. Absolute determinants are required even for an orientation-reversing diffeomorphism.
