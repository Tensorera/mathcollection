# Examples of exact sequences

**Label:** Examples of exact sequences

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-modules.tex#L204-L208)

Every homomorphism sends zero to zero, so maps to or from the zero module are uniquely determined. In $0\to A\to A\oplus B\to B\to0$ the first nonzero map is injective, the second is surjective, and its kernel consists of the pairs $(a,0)$, exactly the image of the first. Interchanging the coordinates proves the other sequence. For $C\subseteq D$ the quotient projection is onto with kernel $C$, the image of the injective inclusion. Taking $C=\ker f$ in $A$ and $C=\operatorname{Im}f$ in $B$ gives the coimage and cokernel sequences. Joining them via $f$ gives exactness at $A$ because the inclusion has image $\ker f$, and at $B$ because the quotient has kernel $\operatorname{Im}f$.

In general exactness at $A$ in $0\to A\xrightarrow f B$ says $\ker f=0$, and exactness at $C$ in $B\xrightarrow g C\to0$ says $\operatorname{Im}g=C$. Exactness at $B$ gives $\operatorname{Im}f=\ker g$, hence $gf=0$. If $g$ is onto, the first isomorphism theorem gives $\operatorname{Coker}f=B/\ker g=\operatorname{Coim}g\cong C$.
