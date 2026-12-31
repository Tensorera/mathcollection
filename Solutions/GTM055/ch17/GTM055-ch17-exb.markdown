# Chapter 17 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L28-L34)

**Status:** Solved

Put $s=1/p+1/q=1-1/r$. Then $ps$ and $qs$ are conjugate. Applying Hölder to $|f|^{1/s}$ and $|g|^{1/s}$ gives

$$\int|fg|^{1/s}\,d\mu\le\|f\|_p^{1/s}\|g\|_q^{1/s}.$$

Raising to $s$ gives $\|fg\|_{1/s}\le\|f\|_p\|g\|_q$. The conjugate exponents $1/s$ and $r$ now give the required three-factor inequality.

For $k$ factors, the case $k=1$ is equality and $k=2$ is Hölder. Assume the assertion for $k-1$ factors. Put $s=\sum_{i<k}1/p_i=1-1/p_k$. Apply the induction hypothesis to $|f_i|^{1/s}$ with exponents $sp_i$ for $i<k$, whose reciprocals sum to one. Raising the resulting inequality to $s$ gives $\|\prod_{i<k}f_i\|_{1/s}\le\prod_{i<k}\|f_i\|_{p_i}$. Hölder with the final factor proves the assertion. If infinity exponents are admitted, their factors can first be bounded by their essential suprema.
