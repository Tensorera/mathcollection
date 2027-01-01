# §7.2 Remarks (14)

**Label:** §7.2 Remarks (14)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L61-L77)

For $T(x)=x^2$ and $x,y>2$, each successive difference is the preceding difference multiplied by the sum of the current positive coordinates, which exceeds one. Thus $d_n(x,y)=|x^q-y^q|$ with $q=2^{n-1}$. By the mean-value theorem this is at least $q2^{q-1}|x-y|$. In particular $d_n(x,y)\le\varepsilon$ implies $|x-y|\le\varepsilon/(q2^{q-1})$ as stated.

Spanning centers may lie outside $[3,4]$, so apply the estimate to two points of $[3,4]$ covered by the same orbit ball. Their orbit distance is at most $2\varepsilon$, and their ordinary distance is therefore at most $2\varepsilon/(q2^{q-1})$. Each ball covers a portion of the interval of at most that diameter. Covering an interval of length one requires at least $q2^{q-1}/(2\varepsilon)=2^{n-2}2^{2^{n-1}-1}/\varepsilon$ centers. Thus $n^{-1}\log r_n(\varepsilon,[3,4])\to\infty$. The exponent in line 76 must retain the nested power of two from line 70.

There is a hypothesis defect. Squaring is not uniformly continuous on the Euclidean real line, since $j$ and $j+1/j$ approach each other while their squares differ by $2+j^{-2}$. The calculation establishes the infinite rate for this continuous map under the orbit-count formula, but it is not an example within the section's $UC(X,d)$ class. The weaker printed bound in line 76 still holds since $2^{n-1}\ge 2n-2$ for integers $n\ge1$ (check $1,2,3$ and then double), but alone it gives only a finite lower bound on the rate.

For an example within $UC$, take the left shift on $X=\mathbb N^{\mathbb N_0}$ with $d(x,y)=\sup_{i\ge0}2^{-i}\mathbf1_{x_i\ne y_i}$. It is $2$-Lipschitz. The set $K=\prod_{i\ge0}\{1,\ldots,i+1\}$ is compact since the metric induces the product topology of discrete alphabets. At any $0<\varepsilon<1$ a spanning center must match all first $n$ symbols of each point it covers. There are $n!$ prefixes, so the rate is infinite (at least half the factors are $\ge n/2$).
