# Theorem 5.8 (Riemann-Roch-Hirzebruch) — index and consequences

**Label:** Theorem 5.8 (Riemann-Roch-Hirzebruch) — index and consequences

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L269)

Choose Hermitian metrics and consider $D=\bar\partial_E+\bar\partial_E^*$ from even to odd antiholomorphic forms. Its full graded square is $\bar\Box_E$. The symbol of the full operator is invertible away from zero because its square is the positive elliptic Laplacian symbol. The even-to-odd operator is therefore elliptic. Its adjoint is the odd-to-even part, and the energy identity identifies their kernels with the even and odd harmonic forms respectively. Consequently $\operatorname{ind}D=\sum_q(-1)^qh^{0,q}(E)$.

Apply the Atiyah–Singer index theorem in its complex-orientation form. On a compact almost complex manifold, the index of an elliptic operator whose symbol is the complex Thom symbol tensored with $E$ is $\langle\operatorname{ch}(E)\operatorname{Td}(T^{1,0}X),[X]\rangle$. Here the symbol is precisely that exterior multiplication and contraction symbol on $\Lambda^{0,*}\otimes E$. This proves the formula using the general index theorem cited in the source.

The right side is an integer because it is the index. It depends on the underlying complex topological bundles $E,T^{1,0}X$ and orientation through their characteristic classes. This is the precise sense of topological dependence. Arbitrary changes of the almost complex tangent bundle need not preserve those data. In complex dimension one for a line bundle the top component is $c_1(E)+c_1(TX)/2$. Since $c_1(TX)[X]=2-2g$, the formula reduces to $\chi(E)=\deg E+1-g$ on a connected compact Riemann surface.
