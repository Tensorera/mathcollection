# 15.3.1, Remark (1)

**Label:** 15.3.1, Remark (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L75)

Let $f\in L_E^1$. By 15.3.1 it lies in $L^2$. For any $E$-spectral $h\in L^2$ and integer $k\geq1$, the moment bound gives $\|h\|_{2k}^{2k}\leq(2kB^2\|h\|_2^2)^k$, taking $B\geq1$ for nonempty $E$. Since $k!\geq(k/e)^k$, Tonelli gives

```math
\int e^{t|h|^2}\,dm\leq1+\sum_{k\geq1}(2etB^2\|h\|_2^2)^k
```

for $t>0$. The series converges when its ratio is below one. Given $c>0$, take an $E$-spectral finite Fourier polynomial $P$ with $h=f-P$ sufficiently small in $L^2$ that $4ecB^2\|h\|_2^2<1$. Then $e^{c|f|^2}\leq e^{2c\|P\|_\infty^2}e^{2c|h|^2}$ is integrable. Nonpositive real $c$ are immediate, and complex $c$ follow by bounding the modulus with the real part of $c$.

**Source defect.** The estimate depending on $p$ is (15.3.1), rather than (15.3.2).
