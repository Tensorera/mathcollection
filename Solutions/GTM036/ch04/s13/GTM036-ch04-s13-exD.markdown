# GTM036 · 13D

- **Statement:** [ch04-ex01-problems.tex · 13D](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch04-ex01-problems.tex)
- **Status:** Solved

(a) False with the closure. Take $B=(0,1)$, both translations zero and $t_1=0,t_2=1$. The left side contains zero and the right does not. With actual membership in the scaled set the inclusion follows from convexity by weights $(t_2-t_1)/t_2,t_1/t_2$ when $t_2>0$, and is immediate at zero.

(b) Put $d=x_1-x_2$. For $0\le t_1<t_2$ the map $b\mapsto(d+t_1b)/t_2$ sends $B$ into itself. Iterating from any point converges by geometric summation to $d/(t_2-t_1)$, hence this belongs by sequential closedness. For equal positive scales iteration gives $b+nd/t_2\in B$, forcing $d=0$ by dividing by $n$ and boundedness with Hausdorff uniqueness. Equal zero scales force equal translations.

(c) Zero outer scale forces zero inner scale by distinct points. Otherwise a ratio above one makes differences of two iterates grow geometrically, impossible since $B-B$ is bounded (divide by the growing factor).

(d) Necessity follows by (c). For sufficiency translate by $(t_2-t_1)b$ for any $b\in B$ and use convexity as in (a).
