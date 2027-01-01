# Theorem 5.2, verification of the generator in the one-edge case

**Label:** Theorem 5.2, verification of the generator in the one-edge case

[Definition of the generator](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s05-the-fundamental-group-of-a-graph.tex#L16) · [Prompt](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s05-the-fundamental-group-of-a-graph.tex#L30)

**Status:** Solved

Let $e$ be the only edge outside the maximal tree $T$, directed from $a$ to $b$. Let $P$ be the unique reduced tree path from $b$ to $a$, taking the constant path when $a=b$. Then $C=eP$ traverses the unique simple cycle once. Indeed a repeated vertex on $P$ would give a reduced closed subpath in the tree. The edge $e$ is outside the tree and cannot repeat in $P$.

Let $A$ be the tree path from $v_0$ to $a$ and $B$ the tree path from $b$ to $v_0$ as in the theorem. Since the tree is contractible, its paths $B$ and $P\bar A$ with the same endpoints are homotopic relative to their endpoints. Therefore the asserted generator satisfies $[AeB]=[A(eP)\bar A]$.

The source proves that the cycle $C$ is a deformation retract of $X$. Its once-around class generates $\pi(C,a)\cong\mathbb Z$ and therefore generates $\pi(X,a)$ under inclusion. Changing base point along $A$ carries that generator to $[A(eP)\bar A]$, exactly the prescribed class at $v_0$. This covers the loop-edge case as well.
