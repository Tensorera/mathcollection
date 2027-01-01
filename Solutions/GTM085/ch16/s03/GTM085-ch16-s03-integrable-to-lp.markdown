# 16.3.4

**Label:** 16.3.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L108)

Suppose $U\in\mathfrak m(L^1,L^p)$ with $1<p\leq\infty$. Write $Uf=A*f$ by 16.3.1(4). For the Fejér kernels $F_j$, $\|A*F_j\|_p\leq\|U\|$. If $p<\infty$, reflexivity gives a weakly convergent subsequence. For $p=\infty$, use weak-star compactness of the ball in $(L^1)^*$ and separability of $L^1$. Denote the limit by $k\in L^p$. Testing against characters gives $\widehat k(n)=\lim_j\widehat A(n)\widehat F_j(n)=\widehat A(n)$ along the subsequence. Thus $A=k$ and $Uf=k*f$.

Conversely, Young's inequality gives $\|k*f\|_p\leq\|k\|_p\|f\|_1$. Convolution commutes with translations and polynomial convolutions. Its Fourier symbol is $\widehat k$, giving $(L^1,L^p)=\mathcal FL^p$. The limiting argument and weak lower semicontinuity also give $\|k\|_p\leq\|U\|$, so equality holds in the operator norm formula.
