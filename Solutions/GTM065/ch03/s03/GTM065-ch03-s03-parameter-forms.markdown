# Chapter III, §3 — differentiation and integration of families of forms

**Label:** Chapter III, §3 — differentiation and integration of families of forms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L167)

Write $\alpha_t=\sum_Ia_I(x,t)dx^I$. On a fixed coordinate change its coefficients are multiplied by a matrix of Jacobian minors depending only on the base point. Differentiation in $t$ and integration over $[a,b]$ commute with this matrix, so both operations respect the transition laws for forms. Smoothness follows from the smooth coefficient functions and differentiation under a finite-interval integral locally on compact coordinate subsets.

The ordinary product rule applied to each coefficient product gives $\frac{d}{dt}(\alpha_t\wedge\beta_t)=\dot\alpha_t\wedge\beta_t+\alpha_t\wedge\dot\beta_t$. There is no graded sign because parameter differentiation has degree zero. The scalar fundamental theorem of calculus gives $\int_a^b\dot\alpha_tdt=\alpha_b-\alpha_a$. Commutation of base partial derivatives with parameter differentiation and integration also proves $d\dot\alpha_t=\frac{d}{dt}d\alpha_t$ and $d\int_a^b\alpha_tdt=\int_a^bd\alpha_tdt$.
