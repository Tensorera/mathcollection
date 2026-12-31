# Example 1.6 — integral two-cycles and the parallelogram period calculation

**Label:** Example 1.6 — integral two-cycles and the parallelogram period calculation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s01-hodge-manifolds.tex#L98)

The period basis identifies the torus smoothly with $(\mathbf R/\mathbf Z)^{2n}$. The integral Künneth theorem gives $H_2\cong\bigwedge^2\mathbf Z^{2n}$, with basis the coordinate two-tori. Their images are exactly the parametrized parallelograms $C_{\alpha\beta}$ for $\alpha<\beta$, with opposite edges identified and orientation $ds\wedge dt$.

For the parametrization $F(s,t)=s\omega_\alpha+t\omega_\beta$ one has $F^*dz_\mu=\omega_{\mu\alpha}ds+\omega_{\mu\beta}dt$ and $F^*d\bar z_\nu=\bar\omega_{\nu\alpha}ds+\bar\omega_{\nu\beta}dt$. Their wedge equals $(\omega_{\mu\alpha}\bar\omega_{\nu\beta}-\omega_{\mu\beta}\bar\omega_{\nu\alpha})ds\wedge dt$. Integrating over the unit square and summing with coefficients $ih_{\mu\nu}/2$ gives precisely $Q_{\alpha\beta}$ from (1.5). Integer entries therefore give integer periods over every integral two-cycle. The form is closed by constancy, positive by $H>0$, and descends by translation invariance, proving it is a Hodge form.
