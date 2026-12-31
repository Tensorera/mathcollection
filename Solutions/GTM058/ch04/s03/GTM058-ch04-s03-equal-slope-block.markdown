# Chapter IV, §3, embedded proof of the equal-slope segment in Lemma 4

**Label:** Chapter IV, §3, embedded proof of the equal-slope segment in Lemma 4

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s03-newton-polygons-for-polynomials.tex#L38) · [Lemma 4](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s03-newton-polygons-for-polynomials.tex#L18)

**Status:** Solved

Write $f(X)=\prod_{i=1}^n(1-c_iX)=\sum_k a_kX^k$, ordering $\lambda_i=v_p(c_i)$ increasingly. Put $S_k=\sum_{i=1}^k\lambda_i$ and $S_0=0$. Every product contributing to $a_k$ has valuation at least $S_k$, so $v_p(a_k)\ge S_k$. Whenever $k=n$ or $\lambda_k<\lambda_{k+1}$, the unique product of least valuation is $c_1\cdots c_k$, and consequently $v_p(a_k)=S_k$. Equality also holds for $k=0$.

Suppose a maximal block $\lambda_{s+1}=\cdots=\lambda_{s+r}=\lambda$ is bordered by strict inequalities when the adjacent indices exist. The endpoint ordinates are then $S_s$ and $S_{s+r}=S_s+r\lambda$. For $s\le k\le s+r$ the bound reads $v_p(a_k)\ge S_s+(k-s)\lambda$. For $k<s$ the preceding slopes are smaller, giving $S_k>S_s+(k-s)\lambda$, and for $k>s+r$ the following slopes are larger, giving the same strict inequality. Thus the indicated line supports all coefficient points from below and touches the two endpoints. Its segment of horizontal length $r$ is exactly the requested Newton polygon edge.
