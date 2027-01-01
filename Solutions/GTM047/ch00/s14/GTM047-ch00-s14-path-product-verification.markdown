# Section 14 — path multiplication verification

**Label:** Section 14 — path multiplication verification

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Path multiplication](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L10)

**Status:** Solved

For based loops $p,q$ the two formulas for $pq$ agree at $1/2$ because $p(1)=q(0)=P_0$. Closed pasting gives continuity, and both endpoints map to $P_0$. Thus this is again a based loop, with $p$ traversed first.

The claim at line 16 concerns associativity of the entire operation. If it were associative, then $(pe)e=p(ee)=pe$ for every loop $p$, where $e$ is constant. On $0\leq t\leq1/4$ this gives $p(4t)=p(2t)$, or $p(s)=p(s/2)$ for every $0\leq s\leq1$. Iteration and continuity give $p(s)=p(0)$ in a Hausdorff space, including the spaces contemplated at line 4. In fact equality on the next interval $1/4\leq t\leq1/2$ already gives $p(s)=P_0$ for $1/2\leq s\leq1$, and doubling smaller positive parameters then proves constancy without any separation assumption. Conversely if all based loops are constant, multiplication is associative. In a pathwise connected space with another point, a path to that point followed by its reverse is a nonconstant based loop. Thus only the one-point pathwise connected space has associative raw loop multiplication.
