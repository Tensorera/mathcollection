# 16.4.7(1)(b) (variation of the linear interpolant)

**Label:** 16.4.7(1)(b) (variation of the linear interpolant)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L321)

For a finite increasing real partition $y_j$, let $u$ be uniform on $[0,1)$ and put $N_j(u)=\lfloor y_j+u\rfloor$. The $N_j(u)$ are nondecreasing integers. Linear interpolation gives $\phi(y_j)=\int_0^1\phi(N_j(u))\,du$. By convexity of $|z|^\beta$,

$$\sum_j|\phi(y_{j+1})-\phi(y_j)|^\beta\leq\int_0^1\sum_j|\phi(N_{j+1}(u))-\phi(N_j(u))|^\beta\,du\leq V_\beta(\phi)^\beta.$$

Repeated integers contribute zero. Points at infinity with limiting value zero follow by taking limits of finite partitions. Conversely every integer partition is a real partition. Thus the interpolant and original sequence have exactly the same $\beta$-variation.
