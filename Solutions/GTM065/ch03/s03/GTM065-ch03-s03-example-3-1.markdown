# Example 3.1

**Label:** Example 3.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L35)

The determinant is homogeneous of degree $r$ by multilinearity in columns, and $\det(gAg^{-1})=\det A$ by multiplicativity. Expand $\det(I+tA)$ by selecting the $A$ column at each index of a subset $S$ and the identity column at the other indices. Expansion along those identity columns leaves the principal minor $\det A_{S,S}$, multiplied by $t^{|S|}$. Thus $\Phi_k(A)=\sum_{|S|=k}\det A_{S,S}$, with $\Phi_0=1$.

Each coefficient is homogeneous of degree $k$ and has real integer coefficients. The equality $\det(I+tgAg^{-1})=\det(I+tA)$ for every $t$ proves invariance coefficient by coefficient. In particular $\Phi_1=\operatorname{tr}$ and $\Phi_r=\det$. The principal-minor expression also proves invariance under transpose.
