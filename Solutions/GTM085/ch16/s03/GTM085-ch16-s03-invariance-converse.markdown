# 16.3.11 (converse for invariant-subspace preserving endomorphisms)

**Label:** 16.3.11 (converse for invariant-subspace preserving endomorphisms)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L392)

Assume $U:F\to F$ is linear and preserves every closed translation-invariant subspace. For each integer $n$, the hyperplane $H_n=\{f:\widehat f(n)=0\}$ is closed by continuity of coefficient evaluation and invariant because translation multiplies that coefficient by a scalar. Hence $UH_n\subset H_n$.

Since $f-\widehat f(n)e_n\in H_n$, applying $U$ and taking the $n$th coefficient gives $\widehat{Uf}(n)=\phi(n)\widehat f(n)$ with $\phi(n)=\widehat{Ue_n}(n)$. This holds for all $f$ and $n$. Thus $U$ is a multiplier and is automatically continuous by the closed graph theorem under the standing Fréchet hypotheses. It has a distributional convolution kernel by 16.3.1(4). For $F=C$ the kernel is a measure by 16.3.2. This proves the requested converse in particular for $C$ and all finite-exponent $L^p$ spaces, without assuming continuity initially.
