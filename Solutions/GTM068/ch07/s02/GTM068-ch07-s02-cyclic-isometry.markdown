# Section 7.2, cyclic subspace isometry

**Label:** Section 7.2, cyclic subspace isometry

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s02-integration-with-respect-to-a-spectral-family.tex#L520)

Fix $f\ne0$ and use $\rho_f(( -\infty,t])=\|E(t)f\|^2$. Nested orthogonal projections satisfy $E(s)E(t)=E(\min(s,t))$. Thus

```math
\langle E(s)f,E(t)f\rangle=\|E(\min(s,t))f\|^2=\int\mathbf1_{(-\infty,s]}\mathbf1_{(-\infty,t]}\,d\rho_f.
```

Expanding finite linear combinations in both arguments proves that the proposed map preserves their inner products, in particular their squared norms. If two representations describe the same vector, the difference has zero norm and its scalar image has zero $L^2$ norm, so the map is well defined on equivalence classes. The formula is linear and isometric. It therefore extends uniquely to an isometry on $H_f$, the closure of the span. The indicator images generate interval step functions by subtraction and their span is dense in $L^2(\rho_f)$ by simple-function approximation for the finite Stieltjes measure. The extended range is complete and dense, hence the entire scalar space.
