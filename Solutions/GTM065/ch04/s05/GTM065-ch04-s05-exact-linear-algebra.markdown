# Chapter IV, §5 — exactness and the positive symbol

**Label:** Chapter IV, §5 — exactness and the positive symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L40)

Suppose $U\xrightarrow A V\xrightarrow B W$ is exact at $V$, with finite-dimensional Hermitian spaces. Then $\operatorname{im}A=\ker B$ and $\operatorname{im}B^*=(\ker B)^\perp$, the latter by the adjoint identity and rank-nullity. Thus $V=\operatorname{im}A\oplus^\perp\operatorname{im}B^*$.

Because $BA=0$, one has $B^*BA=0$ and $AA^*B^*=0$. If $v\in\operatorname{im}A$ and $AA^*v=0$, taking the pairing with $v$ gives $\|A^*v\|^2=0$. Hence $v$ also lies in $(\operatorname{im}A)^\perp$, so $v=0$. The identical argument with $B^*$ proves injectivity of $B^*B$ on $\operatorname{im}B^*$.

More directly, $((AA^*+B^*B)v,v)=\|A^*v\|^2+\|Bv\|^2$. If it vanishes then $v\in(\operatorname{im}A)^\perp\cap\ker B=0$. The operator is positive definite and therefore invertible.
