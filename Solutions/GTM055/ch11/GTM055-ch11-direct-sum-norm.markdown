# Chapter 11 · Direct sum norm

**Label:** If $\mathcal{E}$ and $\mathcal{F}$ are two normed spaces, then it is easy to see that

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L338-L355)

**Status:** Solved

For $x=(x_i)_{i=1}^n$ put $N(x)=\sum_i\|x_i\|_i$. Every term is nonnegative, and the sum is zero exactly when every coordinate is zero. Summing the identities $\|\lambda x_i\|_i=|\lambda|\|x_i\|_i$ gives homogeneity. Summing the coordinate triangle inequalities gives $N(x+y)\le N(x)+N(y)$. This includes the two-summand formula.

The inequalities $\max_i\|x_i\|_i\le N(x)\le n\max_i\|x_i\|_i$ show that convergence and the Cauchy condition are both coordinatewise. If all factors are complete, the coordinate limits of a Cauchy sequence give its limit in the sum. Conversely a Cauchy sequence in one factor may be inserted in that coordinate with all others zero. A limit in the complete sum has all other coordinates zero by the same estimates and gives a limit in the chosen factor.
