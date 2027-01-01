# Chapter 4 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L172-L195) · [Example 3Q](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L478-L498)

**Status:** Solved

Write $s_D=\sum_{\gamma\in D}\lambda_\gamma$. If the net converges, it is Cauchy. Choose a finite threshold $F$ for $\varepsilon$ and compare $s_{F\cup D}$ with $s_F$ for finite $D$ disjoint from $F$. Their difference is $s_D$, giving the stated criterion. Conversely apply that criterion with $\varepsilon/2$. For $D,E\supseteq F$ the sets $D\setminus E$ and $E\setminus D$ avoid $F$, so $|s_D-s_E|\le|s_{D\setminus E}|+|s_{E\setminus D}|<\varepsilon$. Completeness of $\mathbb C$ and [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L167) give convergence.

For each $n$, the indices with $|\lambda_\gamma|\ge1/n$ lie in the finite threshold set for $1/n$ by considering singletons. Their countable union contains the support.

To prove absolute summability choose a threshold $F$ for $\varepsilon/4$. For finite $D$ disjoint from $F$, split the real parts according to sign. The sum of their absolute values is bounded by the sum of the moduli of the two corresponding complex subsums, hence by $\varepsilon/2$. The same holds for imaginary parts. Therefore $\sum_D|\lambda_\gamma|<\varepsilon$ by $|z|\le|\Re z|+|\Im z|$. The criterion proves absolute summability. Its converse follows from the triangle inequality, which also gives $|\sum_\gamma\lambda_\gamma|\le\sum_\gamma|\lambda_\gamma|$ by passing to finite-sum limits.

Every subfamily is absolutely summable by the same criterion. For two disjoint blocks the finite-sum net splits into the two corresponding sums, and each restricted finite set eventually contains any prescribed finite subset of its block. Passing to limits gives additivity, hence also finite additivity by induction.

For an arbitrary partition write $b_\delta=\sum_{\Gamma_\delta}\lambda_\gamma$. Every finite sum of $|b_\delta|$ is at most the total absolute sum, by the inequality just proved and finite additivity. Thus the nonnegative family is summable. Given $\varepsilon>0$ choose finite $F\subseteq\Gamma$ with absolute sum outside $F$ at most $\varepsilon/2$, using the absolute Cauchy criterion and taking suprema. Let $H$ consist of the finitely many blocks meeting $F$. For finite $J\supseteq H$, finite additivity and the two-block formula give

```math
\left|\sigma-\sum_{\delta\in J}b_\delta\right|\le\sum_{\gamma\notin\bigcup_{\delta\in J}\Gamma_\delta}|\lambda_\gamma|\le\varepsilon/2.
```

This proves the sum over all blocks equals $\sigma$. Applying the result to the row partition and then to the column partition of $\Gamma\times\Delta$ gives both iterated sums and their equality to the original sum.
