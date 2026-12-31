# GTM036 · 3E

- **Statement:** [ch01-ex03-problems.tex · 3E](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch01-ex03-problems.tex)
- **Status:** Solved

On $D=F+C$ the assumption gives $-A\subset D$, so $D$ is a subspace. For $x\in D$ take $q(x)$ to be the infimum of costs
```math
f(u)+\sum t_i p(a_i),\qquad x=u+\sum t_i a_i,\quad u\in F,\ t_i\ge0,\ a_i\in A.
```
Allow empty sums. On $F$ each cost is at least $f(x)$ by normalizing the sum with its total positive weight and applying domination and convexity (zero weight is immediate). Equality is attained by the empty sum. Elsewhere concatenating with one fixed representation of $-x$ bounds costs below by minus its cost since zero has minimum cost zero. Thus $q$ is finite, subadditive by concatenation and positively homogeneous by reversible scaling and $q(0)=0$. Apply 3.4 on $D$ and extend algebraically by 1E. Single-term costs give the required bound. Negating both data and the resulting extension proves the concave dual.
