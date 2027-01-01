# 13.9.1 (reduction to normalized nonnegative functions)

**Label:** 13.9.1 (reduction to normalized nonnegative functions)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L12-L24)

Suppose the desired estimate is known with constant $C$ for nonnegative $g\in L^2$ with $\int g\,dx=1$. If $g\geq0$ has positive integral $b$, apply that estimate to $g/b$ at height $\lambda/b$ and use linearity. This gives $m\{|Tg|>\lambda\}\leq C\|g\|_{L^1(dx)}/\lambda$. The zero integral case is immediate.

For complex $f$ write $f=g_1-g_2+i(g_3-g_4)$ using the positive and negative parts of its real and imaginary components. All $g_j$ are nonnegative and in $L^2$. The pointwise triangle inequality implies $\{|Tf|>\lambda\}\subset\bigcup_j\{|Tg_j|>\lambda/4\}$. Since $\sum_jg_j=|\operatorname{Re}f|+|\operatorname{Im}f|\leq\sqrt2|f|$, summing the four estimates proves (13.9.1) with absolute constant $4\sqrt2C$. Thus the stated reduction is valid.
