# Chapter 17 · Lemma 17.3.

**Label:** Lemma 17.3.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L327-L348)

**Status:** Solved

Let $C=\sum_n\|g_n\|_p<\infty$. For finite $p$, put $H_m=\sum_{n\le m}|g_n|$. Minkowski gives $\|H_m\|_p\le C$. Monotone convergence applied to $H_m^p$ gives $\int(\sum_n|g_n|)^p\,d\mu\le C^p$. Thus the absolute sum is finite almost everywhere. The pointwise series there, extended by zero on the exceptional measurable null set, is measurable and dominated by that absolute sum. Hence $\|g\|_p\le C$.

For $p=\infty$, remove the countable union of the null sets where $|g_n|>\|g_n\|_\infty$. On the remaining set the series converges absolutely and uniformly by the numerical majorant, with absolute sum at most $C$. This proves the omitted endpoint and the same norm estimate. Applying the argument to any tail also bounds its norm by the corresponding numerical tail.
