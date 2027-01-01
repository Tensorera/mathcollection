# Section 32 — pseudo-cell closure verification

**Label:** Section 32 — pseudo-cell closure verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch31-s01-handle-decompositions-of-tubes-32.tex#L164)

**Status:** Solved

Lemma 1 gives $\overline U\subset U\cup\partial D'$. Suppose some $x\in\partial D'$ were absent from $\overline U$. A small neighborhood of $x$ in the two-cell union $C_1'\cup C_2'$ would then miss $U$. Use the original ball pair via $h^{-1}$. The splitting disk is a properly embedded disk separating the two balls, and near a point of its rim there are interior points on its two sides joined through a small interior neighborhood of that point. The construction takes place in $W$, whose intersection with the outer boundary of the union is exactly the rim. In particular arcs on the two outer boundary disks, ending close to the missing rim point and otherwise away from the rim, miss $W$ and hence miss $U$.

Join each $v_i'$ to its respective outer boundary disk by an arc avoiding $W$. Such arcs may be chosen along the core away from the middle point and thence through the outer part of the dual cell, as in the dual-cell construction. Equivalently, in the original product model the neighborhood of the splitting disk may be restricted at the outset to a thin middle slab, with the two vertices on the opposite outer sides. Continue along the two boundary disks to the neighborhood of $x$ and pass between them there. The compact portions of this path off the rim can be pushed slightly into the interior while staying off $U$, since their boundary neighborhoods avoid the closed set $W$. The portion at $x$ has already been chosen off $\overline U$. This gives an interior path from $v_1'$ to $v_2'$ avoiding $U$, contradicting separation. Thus every point of $\partial D'$ is a limit of $U$, and $\overline U=U\cup\partial D'$.
