# §6. Counterexample to the compact-pair inverse-limit conjecture

**Label:** §6. Counterexample to the compact-pair inverse-limit conjecture

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch07-s06-ex01-exercises.tex#L28)

Let $X$ be the mapping telescope of $S^1\xrightarrow{2}S^1\xrightarrow{2}\cdots$, using degree-two maps, and take $A=\varnothing$, $G=\mathbb Z$. Its height function is bounded on every compact set. Hence the compact finite subtelescopes are cofinal, and each retracts onto its final circle. Their second cohomology groups vanish, so the inverse limit in degree two is zero.

The homology direct limit gives $H_1(X)=\mathbb Z[1/2]$ and $H_2(X)=0$. Thus $H^2(X;\mathbb Z)\cong\operatorname{Ext}(\mathbb Z[1/2],\mathbb Z)$. Present $\mathbb Z[1/2]$ by generators $e_i$ mapping to $2^{-i}$ and relations $r_i=e_i-2e_{i+1}$ for $i\ge0$. The relations are independent by comparing successive lowest indices. They generate the kernel because every finite sum reduces modulo them to an integer multiple of its highest-index generator.

The functional on the relation group taking $r_{2j}$ to $1$ and $r_{2j+1}$ to $0$ cannot extend to the free group. Such an extension would have integer values $x_i$ satisfying $x_i-2x_{i+1}=1$ for even $i$ and $0$ for odd $i$. Iterating gives $x_0=1+4+\cdots+4^{m-1}+4^m x_{2m}$, so $3x_0+1$ is divisible by $4^m$ for every $m$. This would imply $3x_0=-1$, impossible in integers. The functional therefore defines a nonzero Ext class. The restriction map from $H^2(X;\mathbb Z)$ to the compact inverse limit cannot be an isomorphism.
