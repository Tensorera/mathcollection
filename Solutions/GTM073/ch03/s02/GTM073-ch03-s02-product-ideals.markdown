# Ideals in direct products.

**Label:** Ideals in direct products.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch03-s01-ss02-ideals.tex#L310)

Let $P=\prod_iR_i$ and $A=\prod_iA_i$, where $A_i$ is an ideal of $R_i$. The zero tuple lies in $A$. If $x,y\in A$ and $r\in P$, then each coordinate of $x-y$, $rx$ and $xr$ belongs to the corresponding $A_i$ by its ideal properties. Hence $A$ is an ideal of $P$. When all $A_i$ except $A_k$ are zero, these are exactly the tuples in $\iota_k(A_k)$.

For the finite unital converse mentioned in the text, let $J$ be an ideal of $P$ and put $A_i=\pi_i(J)$. Each $A_i$ is an ideal since the projection is surjective. Clearly $J\subseteq\prod_i A_i$. For $a_i\in A_i$, choose $x\in J$ having $i$th coordinate $a_i$. Multiplying by the tuple with $1_{R_i}$ in that coordinate and zeros elsewhere yields $\iota_i(a_i)\in J$. Since the index set is finite, any tuple in $\prod_iA_i$ is the finite sum of these individual coordinate tuples. Hence $\prod_iA_i\subseteq J$, proving equality.
