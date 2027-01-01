# Remark after Theorem 1.31

**Label:** Remark after Theorem 1.31

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L172)

Interpret the average as $N^{-1}\sum_{j=1}^N U_T^{k_j}f$, with $k_1<k_2<\cdots$. The printed exponent lacks its running subscript. Subtract the mean of $f$ and write $U=U_T$, so it suffices to work with $f\perp1$.

Suppose $T$ is strongly mixing. Then $c_h=\langle U^hf,f\rangle\to0$. For $i<j$, the isometry property gives $\langle U^{k_j}f,U^{k_i}f\rangle=c_{k_j-k_i}$. Choose $H$ such that $|c_h|<\varepsilon$ for $h\ge H$. There are at most $NH$ ordered pairs with $i<j$ and $k_j-k_i<H$, since $k_j-k_i\ge j-i$. Expanding the squared norm gives

```math
\left\|\frac1N\sum_{j=1}^N U^{k_j}f\right\|_2^2\le\frac{(1+2H)\|f\|_2^2}{N}+\varepsilon.
```

The limit is zero since $\varepsilon$ was arbitrary.

Conversely assume the stated convergence for every increasing sequence and every centered $f$. For any $g\in L^2$, if $\langle U^nf,g\rangle$ fails to tend to zero, some subsequence has modulus at least $\varepsilon>0$. Partition the complex plane into four quadrants and pass to an infinite subsequence in one quadrant. Multiplication by a fixed unit scalar makes every real part at least $\varepsilon/\sqrt2$. The inner products of the corresponding subsequence averages with $g$ then cannot tend to zero, contradicting norm convergence. Thus all centered correlations tend to zero. Restoring constants and taking indicators proves strong mixing.
