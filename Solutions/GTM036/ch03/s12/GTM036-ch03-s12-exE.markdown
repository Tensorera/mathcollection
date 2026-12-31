# GTM036 · 12E

- **Statement:** [ch03-ex04-problems.tex · 12E](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch03-ex04-problems.tex)
- **Status:** Solved

For a closed graph and each target zero neighborhood choose a smaller convex circled neighborhood. The closure of its inverse image is a barrel by linearity and absorption, hence a neighborhood. This verifies 11.1(ii), giving continuity under the stated target hypotheses.

Conversely let $p$ be the gauge of a barrel $B$. Its closed unit ball is $B$ by closedness and radial scaling, so $p$ is lower semicontinuous. Map $E$ by $Q$ into the Banach completion of the normed quotient by $\ker p=N$. If $x_i\to0$ and $Qx_i\to y$, for any $z\in E$ lower semicontinuity gives $p(z)\le\liminf p(z-x_i)=\|Qz-y\|$. Approximate $y$ by $Qz$ to get $\|y\|=0$. Translation proves graph closedness. The hypothesis gives continuity of $Q$, hence of $p$, making $B$ a neighborhood.

For reversal take the identity from an infinite dimensional Banach space into itself with strongest locally convex topology. The latter is complete by 14D and barrelled by 12D. The graph is closed since both topologies dominate the Hausdorff norm topology. Continuity fails by 6I since the stronger topology is nonmetrizable.
