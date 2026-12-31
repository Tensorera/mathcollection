# Chapter 12 · Lemma 12.8.

**Label:** Lemma 12.8.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L691-L699)

**Status:** Solved

Let $S_N=\sum_{j=0}^NT^j$. Submultiplicativity gives $\|T^j\|\le\|T\|^j$ for positive $j$, so the series converges in the complete operator space when $\|T\|<1$. Write $S$ for the norm limit. For every $N$, $S_NT=TS_N=\sum_{j=1}^{N+1}T^j=S_N-I+T^{N+1}$. Both right and left multiplication by $T$ are norm continuous because each multiplies norm errors by at most $\|T\|$. Since $\|T^{N+1}\|\to0$, passage to the limit yields $ST=TS=S-I$. Consequently $S(I-T)=(I-T)S=I$, so the Neumann series is the two-sided bounded inverse.
