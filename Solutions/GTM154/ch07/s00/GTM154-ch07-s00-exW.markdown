# GTM154 · Chapter 7 · W.

- **Statement:** [ch04-s07-ex01-problems.tex · W.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-ex01-problems.tex)
- **Status:** Solved

(i) Choose an open cube around the point inside $U$ with all partial derivatives bounded in modulus by $M$, possible by continuity and finiteness. Join any two points of this cube by changing one coordinate at a time. The one-dimensional mean value theorem bounds the total change by $M\sum_i|x_i-y_i|\le M\sqrt n\|x-y\|_2$.

(ii) For endpoints $x^0,x^0+h$ the same telescoping gives $\sum_i h_i\partial_i f(z_i)$ for intermediate points within $\|h\|_2$ of $x^0$ (zero steps contribute zero). Subtract $\sum_i h_i\partial_i f(x^0)$. The error is at most $\sqrt n\|h\|_2$ times the largest partial derivative change, tending after division by $\|h\|_2$ to zero by continuity. This gives differentiability.

(iii) Intersect the finitely many local neighborhoods and take the Euclidean norm of the component Lipschitz constants. Stack the component derivatives as matrix rows. The vector error has norm $o(\|h\|_2)$ since each of finitely many components does.
