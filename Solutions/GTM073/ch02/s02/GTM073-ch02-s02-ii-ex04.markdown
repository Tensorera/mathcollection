# 4.

**Label:** 4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex02-exercises.tex#L23-L27)

First prove by induction on the order that each finite abelian $p$-group $P$ is a direct sum of cyclic $p$-groups. The trivial case is immediate. Otherwise choose $x$ of maximal order. By induction $P/\langle x\rangle$ is a direct sum of cyclic groups with generators $\bar y_i$. Exercise 3 supplies lifts $y_i$ of precisely the same orders. These lifts together with $x$ generate $P$. A relation projected to the quotient forces every coefficient of $y_i$ to be divisible by its order, so the corresponding terms vanish individually. The remaining term in $\langle x\rangle$ also vanishes. Thus the sum of these cyclic groups is direct.

For finitely generated abelian $G$, Corollary 1.7 makes $T=G_t$ finitely generated. Its torsion generators have finite orders, so $T$ is finite. By Exercise 7 it is the direct sum of its primary subgroups, only finitely many of which can be nonzero. Each is a finite abelian $p$-group and has the decomposition just proved.

Finally $G/T$ is finitely generated and torsion-free, since $ng\in T$ for $n>0$ implies $g\in T$. By §1 Exercise 9 it has a finite free basis. Sending that basis to arbitrary lifts defines a section, so $G$ is the direct sum of $T$ and a finite sum of infinite cyclic groups. This proves Theorem 2.2 independently of Theorem 2.1.
