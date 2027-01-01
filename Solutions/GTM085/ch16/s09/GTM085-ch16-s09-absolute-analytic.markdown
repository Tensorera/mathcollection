# 16.9.2(iii)

**Label:** 16.9.2(iii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L10)

Only the values of $\varphi$ on $\mathbb Z_+$ matter because every $f\in C_{\mathbb Z_+}$ has zero coefficients elsewhere. If this restriction is square summable, Cauchy–Schwarz and Plancherel give $\sum_{n\geq0}|\varphi(n)\widehat f(n)|\leq\|\varphi|_{\mathbb Z_+}\|_2\|f\|_\infty$.

Conversely, the absolute multiplier property gives a uniform bound for this sum by the closed graph theorem. On any finite $F\subset\mathbb Z_+$, insert arbitrary signs in the resulting coefficient functional and extend it by Hahn–Banach to obtain a measure of uniformly bounded variation with those prescribed nonnegative-frequency coefficients and zero coefficients on $\mathbb Z_+\setminus F$. Convolve with a polynomial of $L^1$ norm at most two whose coefficients equal one on $F$. The analytic projection estimate (16.9.1) gives a uniform $L^{1/2}$ bound for the signed polynomial. Averaging over independent signs and using the lower Khintchine inequality gives $c(\sum_{n\in F}|\varphi(n)|^2)^{1/4}\leq C$ independent of $F$. Exhaustion proves square summability. The details of the projection and measure construction are given in the following entries.
