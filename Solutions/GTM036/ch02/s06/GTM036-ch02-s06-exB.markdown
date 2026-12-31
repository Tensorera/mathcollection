# GTM036 · 6B

- **Statement:** [ch02-ex03-problems.tex · 6B](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex03-problems.tex)
- **Status:** Solved

Continuity gives $\delta>0$ such that $p(x)<\delta$ implies $q(Tx)<1$. Scaling by $\delta/2$ bounds the unit-ball supremum $r$ by $2/\delta$. Normalizing gives $q(Tx)\le r p(x)$ when $p(x)>0$, and otherwise arbitrary multiples stay in the ball so $q(Tx)=0$. This bound implies continuity by applying it to differences. Any nonnegative bound dominates $r$ (nonnegativity matters for identically zero $p$).

Taking suprema gives subadditivity and absolute homogeneity. If $q$ separates points, zero bound implies zero map. Otherwise choose nonzero $y$ with $q(y)=0$ and a nonzero algebraic functional $h$ on the nonzero domain. Then $x\mapsto h(x)y$ is nonzero with zero bound. Scalar targets therefore give the stated dual norm. Reading the malformed final supremum as over $\|f\|\le1$, the upper bound is immediate and equality follows by extending $ax\mapsto a p(x)$ by 3.7 with majorant $p$, also valid for $x=0$.
