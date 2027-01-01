# Lemma 6.11

**Label:** Lemma 6.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s03-interpretation-of-ergodicity-and-mixing.tex#L4-L64)

Write $C_j(f,g)=\int(f\circ T^j)g\,d\mu-\int f\,d\mu\int g\,d\mu$. For continuous $f$ and $g,h\in L^1$, $|C_j(f,g)-C_j(f,h)|\le2\|f\|_\infty\|g-h\|_1$. For $F,f,G\in L^2$, invariance and Cauchy–Schwarz give $|C_j(F,G)-C_j(f,G)|\le2\|F-f\|_2\|G\|_2$. Both bounds are independent of $j$, hence apply equally to averages and subsequences.

(i) Ergodicity gives convergence to zero of the Cesàro averages of $C_j$ for all $L^2$ pairs by the mean ergodic theorem. For continuous $f$ approximate any $g\in L^1$ by bounded truncations in $L^2$ and use the first estimate. Conversely the stated convergence covers continuous $f$ and $G\in L^2\subset L^1$. Density of continuous functions in $L^2$ and the second estimate give the full $L^2$ criterion. Taking the indicator of an invariant event in both positions gives $\mu(E)=\mu(E)^2$, proving ergodicity.

(ii) Strong mixing gives ordinary convergence $C_j\to0$ for $L^2$ pairs by simple-function approximation of the event criterion. The first estimate extends it to the requested tests. Conversely the second gives convergence for all $L^2$ pairs and in particular for indicators, proving strong mixing.

(iii) Weak mixing gives $N^{-1}\sum_{j<N}|C_j(F,G)|\to0$ for every $L^2$ pair. Choose countably many dense pairs in $L^2\times L^2$, indexed by $r$. For each $k$ the set $B_k$ of times where one of the first $k$ correlations has modulus at least $1/k$ has density zero. These sets increase. Choose increasing $N_k$ so $|B_k\cap[0,N)|/N<1/k$ whenever $N\ge N_k$. Set $J=\bigcup_k(B_k\cap[N_k,N_{k+1}))$. For $N_k\le N<N_{k+1}$ its initial segment is contained in $B_k$, so $J$ has density zero. Off $J$ all the countable correlations tend to zero. The uniform $L^2$ bounds in both variables extend this to every $L^2$ pair. Truncation and the first estimate give every requested continuous and $L^1$ pair with this same $J$. Conversely convergence off one density-zero set extends by the second estimate to indicator pairs. Their correlations are bounded, so their absolute Cesàro means tend to zero, proving weak mixing.

In lines 27 and 33 the second integral is that of $g$, and the time variable in (iii) is $n\to\infty$ with $n\notin J$.
