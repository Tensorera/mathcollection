# Theorem 2.4

**Label:** Theorem 2.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L80-L146) · [Operator properties](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L64-L68)

For any measurable $B$, multiplicativity on bounded functions gives $(V\chi_B)^2=V\chi_B$. A complex number satisfying $z^2=z$ is zero or one. Thus $V\chi_B$ is the indicator of a unique measure-algebra class $\Phi([B])$. Null-equivalent representatives have identical $L^2$ indicators, so this assignment is well-defined. Norm preservation gives $m_1(\Phi([B]))=m_2(B)$.

The inverse is also multiplicative on bounded functions. Indeed for bounded $u,v$, their preimages $f,g$ are bounded by (b), and $V(fg)=uv$ gives $V^{-1}(uv)=V^{-1}u\,V^{-1}v$. Repeating the indicator argument gives an inverse to $\Phi$.

The vector $V1$ is an indicator of squared norm one on a probability space, so it equals one almost everywhere. Linearity therefore gives complements. Multiplicativity gives intersections, and complements give finite unions. For a sequence $B_j$ in the target sigma-algebra, the indicators of finite initial unions converge in $L^2$ to the indicator of the full union by continuity from below. Apply the continuous isometry $V$ and use finite-union preservation. The same convergence on the source identifies the limit as the indicator of $\bigcup_j\Phi([B_j])$. Hence $\Phi$ preserves countable unions and, by complements, countable intersections. It is the desired measure-algebra isomorphism.

In the countable-union argument all $B_j$ belong to $\mathcal B_2$, independent of $j$.
