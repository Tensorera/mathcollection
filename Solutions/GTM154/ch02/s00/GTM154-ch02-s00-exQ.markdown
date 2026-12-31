# GTM154 · Chapter 2 · Q.

- **Statement:** [ch02-s03-ex01-problems.tex · Q.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch02-s03-ex01-problems.tex)
- **Status:** Solved

For $0\le u<v$, $v^2-u^2=(v-u)(v+u)>0$, and squares are nonnegative. Multiplying $0<t<1$ by $t$ gives $0<t^2<t$.

(i–ii) On $[0,1]$ the same factorization bounds the change by twice the displacement. Choose $0<h<\min(x,1-x,|x^2-y|/2)$ and move down in (i), up in (ii). The square stays strictly on the original side.

(iii) The set $A$ in the hint contains $y$ and is bounded by one. Its supremum $c$ is below one since choosing $0<h<(1-y)/2$ gives $(1-h)^2>y$, making $1-h$ an upper bound. Now (i) would supply a smaller upper bound if $c^2>y$, while (ii) gives a member above $c$ if $c^2<y$. Strict increase gives uniqueness.

(iv) One squares to itself. For $y>1$ invert the root of $1/y$. Conversely positive squares are positive by J.

(v) For $0\le u<v\le1$, factor the power difference as $(v-u)\sum_{j=0}^{n-1}v^{n-1-j}u^j$. The sum is positive and at most $n$, and positivity persists beyond one. For $0<t<1$ take the supremum of $\{u\in[0,1]:u^n<t\}$, containing $t/2$. It is below one by the bound at $1-h$ for $0<h<(1-t)/n$. The displacement argument above with divisor $n$ forces equality at the supremum. Inversion handles $t>1$, zero and one are their own roots, and strict increase gives uniqueness.
