# Theorem 4.8 — fundamental Kähler commutators

**Label:** Theorem 4.8 — fundamental Kähler commutators

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s04-differential-operators-on-a-kahler-manifold.tex#L136)

(a) The product rule gives $d(\Omega\wedge u)=d\Omega\wedge u+\Omega\wedge du=Ldu$. Taking formal adjoints gives $[\Lambda,d^*]=0$, with $\Lambda=L^*$.

(b) At any specified point choose holomorphic coordinates with $h=I$ and first derivatives zero there, using the quadratic normalization from (4.7). The coefficients of the star then also have zero first derivatives. Write $E_a$ for wedge by the real covector $a$ and $I_a$ for its adjoint. At this point $d^*=-\sum_j(I_{dx_j}\partial_{x_j}+I_{dy_j}\partial_{y_j})$ by the Euclidean formal adjoint calculation. Since $L=\sum_j E_{dx_j}E_{dy_j}$, signed contraction gives $[L,I_{dx_j}]=-E_{dy_j}$ and $[L,I_{dy_j}]=E_{dx_j}$. The first derivatives of $L$ vanish at the point, so $[L,d^*]=\sum_j(E_{dy_j}\partial_{x_j}-E_{dx_j}\partial_{y_j})=i(\bar\partial-\partial)=d_c$. Taking adjoints yields $[\Lambda,d]=-d_c^*$. The point was arbitrary, and the proof uses no compactness.
