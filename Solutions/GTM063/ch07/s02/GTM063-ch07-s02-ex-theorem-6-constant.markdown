# GTM063 · 7.2 · Theorem 6 — verification of the constant

- **Label:** Theorem 6 — verification of the constant
- **Statement:** [Theorem 6](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch07-s02-girth-and-chromatic-number-altering-a-random-graph.tex#L103) and [verification at line 111](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch07-s02-girth-and-chromatic-number-altering-a-random-graph.tex#L111)
- **Status:** Solved

Assume the asserted triangle-free construction with no independent set of size $\lfloor A\sqrt n\log n\rfloor$, taking $A$ sufficiently large, say $A\ge1$. Set $c=1/(4A^2)$ and $u=c(t/\log t)^2$. If $u<2$ the elementary bound $R(3,t)\ge t\ge2$ suffices. Otherwise let $n=\lfloor u\rfloor\ge2$. For $t\ge2$ and $A\ge1$ one has $2A\log t\ge1$, hence $n\le t^2$ and $\log n\le2\log t$. Consequently $A\sqrt n\log n\le A[t/(2A\log t)]2\log t=t$. The constructed graph on $n$ vertices contains neither a triangle nor an independent $t$-set. Thus $R(3,t)>n$, giving $R(3,t)\ge n+1>u$.

The phrase for every $n$ at line 111 cannot literally include $n=1$ because the displayed independence threshold is zero there. Only $n\ge2$ is used. A construction initially valid for sufficiently large $n$ can be extended to the finitely many smaller orders $n\ge2$ by increasing $A$ until the threshold exceeds $n$ there.
