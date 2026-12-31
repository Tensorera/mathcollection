# GTM063 · 2.3 · §3 — generator current ratio

- **Label:** §3 — generator current ratio
- **Statement:** [§3, line 153](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch02-s03-vector-spaces-and-matrices-associated-with-graphs.tex#L153), [equation (3)](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch02-s03-vector-spaces-and-matrices-associated-with-graphs.tex#L117) and [§1, Theorem 1](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch02-s01-graphs-and-electrical-networks.tex#L162)
- **Status:** Solved

In $p=Dw+g$ the coefficients multiplying currents are resistances. The word conductance at lines 117 and 153 is incompatible with Ohm's law for this equation. The added edge is an ideal voltage source with zero series resistance. Give the original edges unit resistance as in Theorem 1 and choose the generator polarity imposing $V(a)-V(b)=1$. Orient its return current from $b$ to $a$ and call that current $I$.

Conservation in the augmented graph gives external injections $I,-I$ at $a,b$ in the original graph. Summing $w_{uv}(V(u)-V(v))$ over the original oriented edges gives $\sum w_{uv}^2=I(V(a)-V(b))=I$. Connectedness and the imposed difference make this positive. Dividing ordinary currents and voltage differences by $I$ therefore gives a unit-current solution on the original graph. This solution is unique because the difference of two solutions has zero injection and hence zero squared-current sum by the same identity.

The average over spanning trees of the signed unit flow along their $a$–$b$ paths is such a solution. Conservation follows tree by tree. For a potential at $u$ take the number of spanning two-forests separating $a,b$ with $u$ on the $a$ side, divided by the number $N$ of trees. Subtraction at $u,v$ cancels forests with both on the same side. Adding $uv$ identifies the two remaining classes with trees using that edge forwards and backwards on the terminal path. Thus $w_{uv}/I=(N(a,u,v,b)-N(a,v,u,b))/N$, with the counts interpreted as actual use of the consecutive edge.
