# GTM011 · 6.3 · Proposition 3.3

- **Statement:** [Proposition 3.3 — ch06-s03-convex-functions-and-hadamard-s-three-circles-theorem.tex](../../../../ConvertedLatex%28EN%29/GTM011/chapters/ch06-s03-convex-functions-and-hadamard-s-three-circles-theorem.tex)
- **Status:** Solved

For both statements use induction. The one-point case is equality or membership, and the two-point case is the definition. If $t_n=1$, only the final point matters. Otherwise the normalized weights $t_j/(1-t_n)$ for $j<n$ form a convex combination $y$ of the first points. For sets, induction puts $y$ in the set and two-point convexity gives $(1-t_n)y+t_nz_n$ in it. For functions, bound $f((1-t_n)y+t_nx_n)$ by $(1-t_n)f(y)+t_nf(x_n)$ and substitute the induction bound on $f(y)$. Conversely specializing each finite assertion to two points gives its definition.
