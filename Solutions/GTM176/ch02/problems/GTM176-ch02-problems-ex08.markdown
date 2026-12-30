# GTM176 · Problem 2-8

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

The action is $n\cdot(x,y)=(x+n,(-1)^ny)$. It is an action: $m\cdot(n\cdot(x,y))=(x+n+m,(-1)^{m+n}y)=(m+n)\cdot(x,y)$.

*Smooth and isometric:* $\mathbb Z$ is discrete, and for each $n$ the map is a Euclidean isometry (a translation composed with a reflection if $n$ is odd). *Free:* $x+n=x$ implies $n=0$.

*Proper:* let $K\subseteq\mathbb R^2$ be compact, contained in $|x|\le R$. If $(n\cdot K)\cap K\ne\varnothing$, then $|n|\le2R$. So $\lbrace n:(n\cdot K)\cap K\neq\varnothing\rbrace$ is finite, hence compact, for every compact $K$, and the action is proper.

By Proposition 2.32 the quotient $M=\mathbb R^2/\mathbb Z$ has a unique smooth structure and Riemannian metric such that the quotient map is a (normal) Riemannian covering. The metric is flat, because the covering is a local isometry from the Euclidean plane. $\blacksquare$
