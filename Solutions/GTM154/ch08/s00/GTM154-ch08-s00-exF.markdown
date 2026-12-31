# GTM154 · Chapter 8 · F.

- **Statement:** [ch08-ex01-problems.tex · F.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch08-ex01-problems.tex)
- **Status:** Solved

Row $i$ contributes at most $M_i\sum_j|x_j|$, giving $\|Tx\|_1\le N_1(A)\|x\|_1$. For $N_1(A)<1$ the map $x\mapsto b+Tx$ contracts the complete coordinate space (Cauchy coordinates converge and finite sums preserve convergence). Its unique fixed point solves $(1-T)x=b$ for each $b$, so the linear map is bijective.

In dimension two take the first column constantly $0.6$ and second zero. The Hilbert–Schmidt norm is $0.6\sqrt2<1$ while $N_1=1.2$. Taking the first row constantly $0.8$ and second zero gives $N_1=0.8$ but Hilbert–Schmidt norm $0.8\sqrt2>1$.
