# Chapter 6 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L83-L85) · [Problem 4D](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L80-L86)

**Status:** Solved

The distance $d_F$ satisfies $|d_F(x)-d_F(y)|\le d(x,y)$ by the triangle inequality and taking infima. Its zero set is $\overline F=F$. Consequently each $G_n=d_F^{-1}(( -\infty,1/n))$ is open and $\bigcap_nG_n=F$, since a nonnegative number below every $1/n$ must be zero.

If $U=X\setminus F$, the increasing closed sets $\{d_F\ge1/n\}$ have union $U$. The empty and full open sets also have constant closed-set representations. Thus every open set is an $F_\sigma$ and every closed set a $G_\delta$.

The continuous functions $h_n(x)=\max(0,1-nd_F(x))$ equal one on $F$ and are eventually zero at every point off $F$. Hence $h_n\to\chi_F$ pointwise and $1-h_n\to\chi_U$. For the empty closed set take the constant zero sequence.

The metric hypothesis matters. In the Sierpiński space $\{0,1\}$ with open sets $\varnothing,\{1\},X$, the closed singleton $\{0\}$ is not a countable intersection of open sets since its only open superset is $X$. Also every continuous real-valued function is constant, as two different values would have disjoint open inverse-image neighborhoods. Thus its nonconstant indicator cannot be a pointwise limit of continuous real-valued functions.
