# GTM154 · Chapter 6 · X.

- **Statement:** [ch04-s05-ex02-problems.tex · X.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s05-ex02-problems.tex)
- **Status:** Solved

Write $L,U$ for the closed lower and upper limits. Membership means respectively $d(x,E_n)\to0$ and some subsequence of distances tending to zero, by the ball tests.

(i) For $a\in A$ the distance is bounded by $\tau(A,E_n)$, giving inclusion. If uniform convergence fails on $L$, choose increasing $n_k$ and $x_k\in L$ with $d(x_k,E_{n_k})>\epsilon$ for fixed $\epsilon>0$. A cluster point $x$ belongs to closed $L$. Along a subsequence approaching it, J bounds these distances by $d(x_k,x)+d(x,E_{n_k})\to0$, impossible.

(ii) For $x\in U$ choose $x_k\in E_{n_k}$ approaching it. Then $d(x,A)\le d(x,x_k)+\tau(E_{n_k},A)\to0$. Conversely if $\tau(E_n,U)$ fails to tend to zero choose increasing indices and points in those sets with distance from $U$ bounded below positively. Any cluster point must belong to $U$, contradicting this bound. Mere nonzero values as printed are insufficient. For $E_n=\{1/n\}$ in the line the distances to $U=\{0\}$ are positive yet every such selection converges.

(iii) For Hausdorff limit $A$, both directed distances vanish so $A\subseteq L\subseteq U\subseteq A$ by closedness. Conversely if the maximum fails to vanish for common limit $F$, one directed distance fails and (i) or (ii) applies.

(iv) By (iii) the subsequence has closed limit $A_0$. Eventual visits persist on subsequences and infinitely many subsequence visits persist in the original. Thus $L\subseteq A_0\subseteq U$, forcing equality for common limit.

(v) Take $E_n=\{(0,0),(n,0)\}$. Only the origin is visited in every neighborhood infinitely often and it is always present. Hausdorff distance to its singleton equals $n$.
