# Equation (2.1) — independence of the symbol construction

**Label:** Equation (2.1) — independence of the symbol construction

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s02-differential-operators.tex#L68)

Choose local coordinates near $x$, take a linear function with differential $v$ there and multiply by a cutoff equal to one near $x$ to obtain $g$. Similarly extend a constant frame column representing $e$ to a smooth section $f$ using a cutoff. Put $b=g-g(x)$.

For $k>0$, every derivative of $b^kf$ of order less than $k$ vanishes at $x$ because at least one undifferentiated factor $b$ remains. For exactly $k$ differentiations, the only surviving terms differentiate each copy of $b$ once and leave $f$ untouched. If $v=\sum_j\xi_jdx_j$, this gives $\partial^\alpha(b^kf)(x)=k!\xi^\alpha e$ for $|\alpha|=k$. The factor $i^k/k!$ cancels this factorial and the factor $(-i)^k$ in $D^\alpha$.

Thus $\sigma_k(L)(x,v)e=\sum_{|\alpha|=k}A_\alpha(x)\xi^\alpha e$. It depends only on $v,e$, is linear in $e$ and $L$, smooth in the base and covector variables and homogeneous of degree $k$. The initial definition uses the intrinsic value of $L$ on a section, so the local formulas agree under all chart and frame changes. For $k=0$ the formula is the fibre map given by the zero-order coefficient, independent of $g$.
