# 13.

**Label:** 13.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L87)

Let $G$ be simple of order sixty. The action on the cosets of any proper subgroup of index $d$ is nontrivial and has normal kernel. Simplicity makes that kernel trivial, so $G$ embeds in $S_d$. Since $4!<60$, every proper subgroup has index at least five.

The number $n_5$ divides twelve and is one modulo five. Simplicity excludes one, so $n_5=6$, contributing $6\cdot4=24$ nonidentity elements of order five. Similarly $n_3$ divides twenty and is one modulo three, so it is four or ten after excluding one. The value four would give a Sylow normalizer of index four. Hence $n_3=10$, contributing twenty nonidentity elements of order three.

Suppose there is no subgroup of index five. Then $n_2$ divides fifteen and is odd, and neither one, three nor five is possible by simplicity and the index bounds. Thus $n_2=15$. Only $60-24-20-1=15$ nonidentity elements remain available for all these subgroups of order four. If each pair intersected trivially, they would require $15\cdot3=45$ elements. Consequently two distinct Sylow 2-subgroups $P,Q$ share a nonidentity element $x$. Their intersection has order two, and both groups are abelian because they have order four. Hence $P,Q\le C_G(x)$.

The centralizer has order divisible by four and strictly greater than four since it contains two distinct order-four subgroups. It is proper because a nonabelian simple group has trivial center, and $G$ cannot be abelian simple of composite order. The possible orders are therefore twelve or twenty, yielding index five or three, respectively. Both contradict our assumptions.

Thus a subgroup of index five exists and gives an embedding $G\hookrightarrow S_5$. Its image has order sixty and index two. The unique index-two subgroup of $S_5$ is $A_5$, since all transpositions are conjugate and generate $S_5$, forcing any nontrivial homomorphism to $C_2$ to be the sign map. Therefore $G\cong A_5$.
