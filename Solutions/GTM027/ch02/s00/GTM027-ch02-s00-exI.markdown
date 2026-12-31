# GTM027 · Chapter 2 · I

- **Statement:** [ch02-ex01-problems.tex, I](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

(a) A nonempty chain union preserves downward closure and joins since any two elements occur together at some stage. It avoids $B$. Start with $A$ and apply Zorn, then repeat in reverse order starting with $B$ and avoiding $A'$.

(b) The displayed family is downward closed and join closed since two auxiliary bounds $y$ may be replaced by their join, and bounds by $c$ require no auxiliary element. It contains the generators and every ideal containing them contains it. For $c$ outside $A'\cup B$ it must meet $B$ by maximality. A witness below $c$ would force $c\in B$, so upward closure gives $c\vee x\in B$ for some $x\in A'$.

(c) For an uncovered $c$, (b) and its dual for $B'$ avoiding $A'$ give $c\vee x\in B'$ and $c\wedge y\in A'$ with $x\in A',y\in B'$. Then $(c\vee x)\wedge y$ lies in $B'$ but equals $(c\wedge y)\vee(x\wedge y)$ in $A'$ by distributivity and downward closure, impossible.
