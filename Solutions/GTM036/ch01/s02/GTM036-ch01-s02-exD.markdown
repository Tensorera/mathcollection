# GTM036 · 2D

- **Statement:** [ch01-ex02-problems.tex · 2D](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch01-ex02-problems.tex)
- **Status:** Solved

(a) Use a shortest positive convex representation. An affine dependence with coefficients $d_i$ would allow subtracting $t d_i$ from weights $w_i$, where $t=\min_{d_i>0}w_i/d_i$, preserving point and sum while deleting a term. Thus at most $n+1$ points suffice. Conversely in higher dimension take zero and $n+1$ independent vectors. Their barycenter requires all vertices by uniqueness. Counts mean at most, allowing repetitions.

(b) For $n\ge1$ only a full simplex with positive weights remains. Let $\lambda_i(y)$ be its continuous affine coordinates and $w_i$ those of the target. If the maximum of $\lambda_i(y)/w_i$ were always unique on $A$, the winning index would be locally constant yet different at different vertices, contradicting connectedness. At a tie let the maximum be $M\ge1$ by weighted averaging. Use weight $1/M$ at $y$ and weights $w_i-\lambda_i(y)/M$ at vertices. These represent the target and at least two vanish.
