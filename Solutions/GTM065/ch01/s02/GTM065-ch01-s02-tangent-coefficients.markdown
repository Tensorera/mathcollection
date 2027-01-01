# Example 2.4 (Tangent bundle) — smoothness of coefficients

**Label:** Example 2.4 (Tangent bundle) — smoothness of coefficients

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch01-s02-vector-bundles.tex#L138)

For $v\in T_pM$, the coefficient is the number $\xi_j(v)=v(x_j\circ h_\alpha)$. A single $v$ specifies no values at other points. Consequently the assertion at line 138 that these coefficients are smooth functions on $U_\alpha$ lacks a choice of varying vectors. Even a choice at every point need not work. On the real line take $v_p=|p|\partial_x|_p$, whose coefficient fails to be differentiable at zero.

Read literally as existence of $\xi_j\in\mathcal E_M(U_\alpha)$ with the displayed values at this particular $p$, the assertion is true. Take the constant functions with values $\xi_j(v)$. Equivalently, pull back the constant coordinate vector field with those components by $h_\alpha$. The resulting smooth field takes value $v$ at $p$ since $dh_{\alpha,p}$ is invertible. No uniqueness of extensions is implied.

Only the numbers enter $\psi_\alpha$. Applying the pushed-forward derivation to $x_j$ gives exactly the formula above, so the fibre map is the linear isomorphism $dh_{\alpha,p}$ in the standard basis. By the chain rule the transition matrix is
$$
g_{\alpha\beta}(p)=D(h_\alpha\circ h_\beta^{-1})(h_\beta(p)).
$$
It is smooth and invertible, establishing the tangent atlas independently of any extensions. The coefficients are then smooth on $T(U_\alpha)$ as coordinate projections, and their composites with any smooth field are smooth on the base. This distinguishes the ambiguous base notation from the false assertion of automatic smoothness for arbitrary pointwise choices.
