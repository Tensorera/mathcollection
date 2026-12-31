# II. The method of indicators. 3.

**Label:** II. The method of indicators. 3.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L46)

**Status:** Solved

For $1\le k\le r\le m$, split $S_k=\sum_{t=k}^m\binom{t-1}{k-1}P_{(t)}$ at $r$. In the first block $k\le t\le r$ each probability is at least $P_{(r)}$, giving $S_k\ge\binom rkP_{(r)}$. For the reverse estimate bound the terms with $t<r$ by using probability one and those with $t\ge r$ by using $P_{(r)}$. This gives

```math
S_k\le\binom{r-1}k+\left(\binom mk-\binom{r-1}k\right)P_{(r)}.
```

Rearrange to obtain the bounds. For $r=m$ they become $(S_k-\binom{m-1}k)/\binom{m-1}{k-1}\le P(\bigcap_j A_j)\le S_k/\binom mk$. For $k=1$ these are $\sum P(A_j)-m+1$ and the arithmetic mean of the marginal probabilities. For $k=m$ both are exact. The lower formula in the question has zero denominator if $k=0$.
