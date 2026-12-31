# §4, Property (b) of trees

**Label:** §4, Property (b) of trees

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s04-trees.tex#L10) · [Connectivity criterion](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s03-ex02-exercises.tex#L12)

**Status:** Solved

Let $u,v$ be distinct vertices of a tree $T$. Connectedness and Exercise 3.2 give an edge path from $u$ to $v$. Delete consecutive inverse pairs until none remain. Each deletion preserves the endpoints and shortens the path, so the procedure terminates in a nonempty reduced path.

If $P,Q$ are two reduced paths from $u$ to $v$, concatenate $P$ with the reverse of $Q$. This is closed. The only possible initial cancellations occur at the junction because both halves are already reduced. They remove the common terminal edges of $P,Q$ in reverse order. If the paths differ, the process leaves a nonempty reduced closed path, which is forbidden in a tree. Hence all edges cancel and $P=Q$. This proves uniqueness.
