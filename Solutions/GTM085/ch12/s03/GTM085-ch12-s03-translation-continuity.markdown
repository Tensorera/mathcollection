# 12.3.2(1)

**Label:** 12.3.2(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s03-convergence-of-distributions.tex#L18-L24) · [Test-function convergence](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s01-concerning-c-infty.tex#L8-L19)

For each $u\in C^\infty$ and every $p\geq0$, $D^pu$ is uniformly continuous on the circle. Therefore

```math
\|D^p(T_{-a}u-T_{-a_0}u)\|_\infty=\sup_t|D^pu(t+a)-D^pu(t+a_0)|\longrightarrow0.
```

Thus $T_{-a}u\to T_{-a_0}u$ in $C^\infty$. By continuity of the distribution $F$, $(T_aF)(u)=F(T_{-a}u)\to F(T_{-a_0}u)=(T_{a_0}F)(u)$. This holds for every test function, which is exactly distributional convergence. For fixed $a$, translation preserves every derivative supremum norm, so the composite functional defining $T_aF$ is indeed continuous and linear.
