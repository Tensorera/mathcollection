# GTM036 · 1C

- **Statement:** [ch01-ex01-problems.tex · 1C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch01-ex01-problems.tex)
- **Status:** Solved

(a) Send $(c_t)$ to $\sum c_t t$. Finite support makes this meaningful, and unique basis expansion gives a linear bijection.

(b) For distinct $a_1,\ldots,a_m$ in the interval the determinant on the first $m$ coordinates is
```math
\left(\prod_j a_j\right)\prod_{i<j}(a_j-a_i)\ne0
```
by factoring each column and using Vandermonde. Thus the continuum many vectors are independent. Choose countably many nonzero factors and a line in each. Their product extended by zeros embeds this sequence space. A countably infinite dimensional direct sum therefore cannot be any scalar product, since finite products have finite dimension.

(c) Restriction to the summands is linear with inverse $(f_t)\mapsto [x\mapsto\sum f_t(x_t)]$ by finite support. Apply (a) and identify $K'$ with $K$ by evaluation at one. Finite products equal finite direct sums, giving the last assertion.
