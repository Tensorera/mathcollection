# 11.4.15 (verification of (11.4.29))

**Label:** 11.4.15 (verification of (11.4.29))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-banach-algebras-and-their-applications.tex#L477-L525) · [Exercise 11.11](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-ex01-exercises.tex#L104-L133)

On each parametrized arc the function $H_k(t)=\Phi(\zeta_k(t))(\zeta_k(t)e-x)^{-1}\zeta'_k(t)$ is continuous by continuity of inversion on the invertible group. Its Riemann sums differ from those on a refinement by at most $\omega_{H_k}(\delta)$ for original mesh at most $\delta$, by summing each subinterval length times the oscillation on its parent interval. A common refinement gives the bound $2\omega_{H_k}(\delta)$ for two sums. Completeness gives a limit $z_k$.

Every bounded linear functional passes through this limit and the finite sums, giving $F(z_k)=\int_0^1F(H_k(t))\,dt$. Summation over the finitely many oriented arcs gives the desired contour identity. For a character $\gamma$, the inverse maps to $(\zeta_k(t)-\gamma(x))^{-1}$ by multiplicativity. Thus the normalized integral has character value $\Phi(\gamma(x))$ by the scalar Cauchy formula with the prescribed contour. Line 525 refers to 11.4.14, but this argument completes the functional calculus in 11.4.15.
