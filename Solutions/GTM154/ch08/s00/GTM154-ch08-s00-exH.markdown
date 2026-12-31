# GTM154 · Chapter 8 · H.

- **Statement:** [ch08-ex01-problems.tex · H.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch08-ex01-problems.tex)
- **Status:** Solved

(i) In coordinates normalized from the starting corner to the ending corner, the first operation draws diagonals through the three successive vertical strips, alternately up, down, up. The second trisects each strip horizontally in its traversal direction, drawing three diagonals alternating horizontal direction. Thus all nine cells occur once on equal parameter intervals and adjacent pieces share endpoints. The new path remains inside the rectangle. At interior times the original diagonal point differs from every rectangle point by strictly less than the full diagonal length for distinct endpoints. At the ends the paths agree. Compactness gives the strict uniform bound. For a collapsed side interpret cells by indexed strips, since geometric cells may coincide. For equal endpoints the printed strict bound fails as both sides are zero.

(ii) Inductively each level pairs $9^n$ equal parameter intervals with squares of side $3^{-n}$, respecting containment by the local construction. Successive uniform differences are at most $\sqrt2\,3^{-n}$ by (i), summable. Completeness gives a continuous uniform limit. On every paired interval all later paths stay inside the corresponding closed square, hence so does the limit. For any square point choose nested cells containing it. Their paired nested closed intervals have a common parameter, whose image must be that point since diameters shrink to zero.

(iii) Starting the same choice in any given cell proves surjectivity there. For $9^{-n-1}<h\le9^{-n}$ two parameters distance $h$ apart lie in one or two consecutive level intervals. Their images are at most two cell diameters apart since adjacent cells share the endpoint image. Thus the distance is at most $2\sqrt2\,3^{-n}\le6\sqrt2\,h^{1/2}$.
