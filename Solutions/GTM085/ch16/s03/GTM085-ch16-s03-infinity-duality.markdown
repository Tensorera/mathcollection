# 16.3.5 (where the finite-exponent proof breaks down)

**Label:** 16.3.5 (where the finite-exponent proof breaks down)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L149)

The functional $f\mapsto Uf(0)$ is still bounded for $p=\infty$. The invalid step would be to infer from boundedness alone that it is integration against an $L^1$ function. The canonical map $L^1\to(L^\infty)^*$ is not onto.

For example, evaluation at zero on the subspace $C\subset L^\infty$ has norm one and admits a Hahn–Banach extension to $L^\infty$. If this extension had an $L^1$ density, its restriction to $C$ would represent the Dirac measure at zero by an absolutely continuous measure, contradicting uniqueness in the Riesz representation theorem.

For the specific functional arising from an m-operator, convolution commutation supplies extra information. The functionals $f\mapsto((UF_j)*f)(0)$ have $L^1$ densities and converge pointwise on $L^\infty$ to $Uf(0)$. Weak sequential completeness of $L^1$ then supplies the required density.
