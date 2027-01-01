# Proposition 6.3.

**Label:** Proposition 6.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss06-classification-of-finite-groups.tex#L31-L37)

A nonabelian group $G$ of order eight cannot have an element of order eight. Nor can every nonidentity element have order two, since then $(xy)^{-1}=xy=yx$ for all $x,y$. Thus choose $a$ of order four. The subgroup $A=\langle a\rangle$ has index two and is normal. Pick $b\notin A$. The quotient has order two, so $b^2\in A$, and $a,b$ generate $G$.

Conjugation by $b$ induces an automorphism of $A$. Its two possibilities send $a$ to $a$ or $a^{-1}$. The former would make $G$ abelian, hence $bab^{-1}=a^{-1}$. Since $b$ commutes with $b^2\in A$ while acting on $A$ by inversion, $b^2=(b^2)^{-1}$. The only possibilities in $A$ are $b^2=e$ and $b^2=a^2$.

In the first case the relations are those of a rotation and reflection of a square, yielding $D_4$. In the second they are satisfied by $a=i,b=j$ in $Q_8$. In either case the relations reduce every word to one of the eight forms $a^ib^j$ with $0\le i<4$, $0\le j<2$. The corresponding presentation therefore has at most eight elements and maps onto both $G$ and the indicated order-eight model, proving the isomorphisms.

Finally $D_4$ has five involutions, its half-turn and four reflections, whereas $Q_8$ has only $-1$ of order two. Thus the models are distinct.
