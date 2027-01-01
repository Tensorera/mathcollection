# Chapter 9 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L332-L340)

**Status:** Solved

First suppose $\sum_n\mu(E_n\triangle E_{n+1})<\infty$. Put $D_n=E_n\triangle E_{n+1}$ and $E=\liminf_n E_n$. Outside $\bigcup_{k\ge n}D_k$ membership is constant from stage $n$ onward, so $E_n\triangle E\subset\bigcup_{k\ge n}D_k$. Consequently $\mu(E_n\triangle E)\le\sum_{k\ge n}\mu(D_k)\to0$. This gives convergence in the mean of the indicators, and $\mu(E)\le\mu(E_1)+\sum_k\mu(D_k)<\infty$. The intersection of the tail unions is null, proving almost everywhere convergence as well.

For an arbitrary Cauchy sequence of classes choose a subsequence with successive distances below $2^{-j}$ at step $j$. The preceding argument gives a finite-measure limit class for that subsequence. The triangle inequality and the Cauchy property give convergence of the original sequence to the same class. No finiteness assumption on the entire space was used.
