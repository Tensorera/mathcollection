# Theorem 4.2

**Label:** Theorem 4.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-remarks.tex#L24-L68)

Define $\phi(0)=0$ and $\phi(x)=x\log x$ for $x>0$. Since $x\log x\to0$ at zero, this is continuous. On $(0,\infty)$, $\phi''(x)=1/x>0$, giving strict convexity there.

For nonnegative weights $\alpha+\beta=1$ with both positive, the boundary case $x=0<y$ gives $\phi(\beta y)=\beta\phi(y)+\beta y\log\beta<\beta\phi(y)$. Interchanging the variables handles $y=0<x$. Equal arguments or a zero weight give equality. This proves the full two-variable convexity assertion with the usual normalized weights.

For finitely many weights remove the zero ones. If a single weight remains the assertion is immediate. Otherwise write $s=\sum_{i<k}\alpha_i$ and $z=s^{-1}\sum_{i<k}\alpha_ix_i$. The two-variable inequality yields $\phi(sz+\alpha_kx_k)\le s\phi(z)+\alpha_k\phi(x_k)$. Induction applied to the normalized first $k-1$ weights gives the desired weighted inequality. Equality requires equality in the induction step and $z=x_k$, so precisely the arguments with positive weights coincide.

**Source defect.** Line 30 states $x+\beta=1$ instead of $\alpha+\beta=1$. Under that literal condition take $x=y=1$, $\beta=0$ and $\alpha=2$. It would assert $2\log2\le0$. The literal equality condition also fails independently. Take $x=1/2$, $y=0$, $\alpha=1$ and $\beta=1/2$. Both sides equal $\phi(1/2)$ although the arguments differ and both weights are positive. The finite-weight version on line 42 supplies the correct normalization, and the proof above establishes that version. The literal two-variable assertion is false.
