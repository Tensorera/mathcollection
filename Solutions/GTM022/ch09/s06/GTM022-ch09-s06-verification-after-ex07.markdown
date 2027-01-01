# Verification after 6.7.

[Embedded request and formulas, lines 16–36](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s06-ex01-exercises.tex#L16-L36) · [State function, Definition 6.4](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s06-insoluble-problems-in-arithmetic.tex#L46-L52) · [Transition rules](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s02-turing-machines.tex#L56-L63)

**Status:** Solved

The displayed left-move clause on line 25 has an unbound $i$ in $\operatorname{seq}(x,i+2)$, and the implications in several clauses have mismatched parentheses. Thus the printed expression is not literally a three-variable formula with the claimed meaning. We spell out the coordinate verification, including the index forced by a left move.

Write $f$ for the input state function, $g$ for the successor state function and $b_j$ for the code of the old tape symbol at relative position $j\in\mathbf Z$. Definition 6.4 gives $f(0)=G(q_\alpha)$, $f(2k+1)=b_k$ and $f(2k+2)=b_{-k-1}$ for $k\ge0$. In particular $f(1)=G(s_\beta)$ is the scanned symbol. The initial two conjuncts of $M_{\alpha,\beta}$ select the applicable instruction, uniquely by determinism. In all cases $g(0)=G(q_\gamma)$.

**Write.** A write of $s_{\beta'}$ gives $g(1)=G(s_{\beta'})$ and $g(y)=f(y)$ for $y>1$. These are the first two implications in the write clause.

**Right move.** New relative position $j$ is old position $j+1$. Therefore

```math
g(2k+1)=f(2k+3),\qquad g(2)=f(1),\qquad g(2k+4)=f(2k+2)\quad(k\ge0).
```

The first equality covers the scanned and rightward squares. The second puts the old scanned square immediately to the left, and the third shifts every remaining leftward square. This is the right-move clause with its implications separately parenthesized.

**Left move.** New relative position $j$ is old position $j-1$. Thus

```math
g(1)=f(2),\qquad g(2k+3)=f(2k+1),\qquad g(2k+2)=f(2k+4)\quad(k\ge0).
```

The last expression must therefore be $\operatorname{seq}(x,y+2)$ when the output position is $y=2k+2$. In particular at $y=2$ the answer must be the old coordinate $4$. A separate unspecified $i$ cannot give the asserted rule. The three displayed equalities are the corrected left-move case.

Each requested output coordinate $r$ uses only old coordinates at most $r+2$, together with coordinates zero and one for the instruction test. Thus a positive sequence code $u$ agreeing with $f$ through $r+2$ suffices. If no instruction matches, the disjunction is false, including the empty-machine case. If a transition exists, the corrected disjunction is true in the standard model exactly for $k=g(r)$.

There is a further proof-theoretic point about line 36. The printed parity tests use implications with existential antecedents. Ground verification of the selected case alone does not automatically disprove all the other existential antecedents in the weak theory $\mathcal N_0$, which has no induction schema. An equivalent standard-model formulation avoiding this issue is to express the cases as a disjunction of positive witnesses. For example the right-move tape part consists of the alternatives $\exists j(r=2j+1\land k=\operatorname{seq}(u,r+2))$, $r=2\land k=\operatorname{seq}(u,1)$, and $\exists j(r=2j+4\land k=\operatorname{seq}(u,2j+2))$, together with the separate state case $r=0\land k=G(q_\gamma)$. Write the other two instruction types by the displayed coordinate equations in exactly this positive form, using distinct bound variables. Conjoin the two instruction tests with these alternatives.

For this explicitly corrected formula every true ground instance has numerical witnesses for the appropriate alternative and every intermediate operation. Exercises 6.6 and 6.7 prove those instances, and existential introduction proves the step formula. Conversely a proof implies truth in the standard model by soundness, and the coordinate calculation then forces the unique correct value. This gives the strong ground verification needed for the construction. The literal formula with the unbound index cannot satisfy the printed assertion.
