# §5.4 Remarks (2)

**Label:** §5.4 Remarks (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s05-remarks.tex#L6)

Every dense forward orbit is contained in a dense bilateral orbit, proving one implication. Conversely let $T$ be minimal and let $U$ be nonempty and open. By Theorem 5.1 the integer translates of $U$ cover $X$. Compactness gives a finite subcover $X=\bigcup_{j=1}^r T^{k_j}U$. Choose $N>\max_j|k_j|$ and apply $T^{-N}$. We get $X=\bigcup_jT^{-(N-k_j)}U$, where every $N-k_j$ is positive. Thus the forward orbit of each point meets each nonempty open set, proving one-sided minimality.

In particular choose $x\in U$ and apply the same positive-time cover. There exists $n>0$ with $T^nx\in U$, giving $U\cap T^{-n}U\ne\varnothing$. Every point is therefore non-wandering, so $\Omega(T)=X$.
