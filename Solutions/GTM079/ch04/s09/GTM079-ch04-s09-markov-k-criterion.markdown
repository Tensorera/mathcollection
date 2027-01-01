# Theorem 4.35

**Label:** Theorem 4.35

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-examples.tex#L14-L44) · [Markov mixing criterion](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L148-L170)

Retain the book's positive stationary weights $p_i$ and nontrivial finite state space. If the two-sided Markov shift is Kolmogorov, Corollary 4.33.1 makes it strongly mixing. Theorem 1.31 then gives irreducibility and aperiodicity of $P$.

Conversely assume $P$ is irreducible and aperiodic. Put $\mathcal K=\sigma(X_j:j\ge0)$ for the coordinate process. Then $\mathcal K\subseteq T\mathcal K$ and $\bigvee_{n\ge0}T^n\mathcal K$ contains every coordinate, hence is the full product sigma-algebra. It remains to prove triviality of the future tail.

Let $B$ be a cylinder word ending at time $b$, with final symbol $i$, and let $A$ be a cylinder word beginning at $a>b$, with initial symbol $j$. The Markov word formula, summing over the intervening states, gives

```math
m(A\cap B)=m(B)(P^{a-b})_{ij}\prod_{u=0}^{r-1}P_{j_u j_{u+1}}=m(B)m(A)\frac{(P^{a-b})_{ij}}{p_j}.
```

Here $j_0=j$ and $r$ is the number of internal transitions of $A$. Zero-probability words satisfy the equality with zero on both sides. Set $\delta_N=\sup_{t\ge N-b,i,j}|(P^t)_{ij}/p_j-1|$. The finite-state convergence theorem gives $\delta_N\to0$, since all $p_j>0$ and there are finitely many pairs.

For fixed $B$ and $N>b$, the estimate $|m(A\cap B)-m(A)m(B)|\le\delta_Nm(A)m(B)$ extends from individual words beginning at time $N$ to their finite unions by disjoint summation. These unions over finite time intervals form a generating algebra of $T^{-N}\mathcal K$. The non-strict inequality is preserved under monotone limits, so the monotone class theorem extends it to every $A\in T^{-N}\mathcal K$.

For a tail event $A$ this holds for every sufficiently large $N$. Let $N\to\infty$ to obtain exact independence from each finite word $B$. A second monotone class argument gives independence from the full sigma-algebra. Taking $B=A$ forces $m(A)=m(A)^2$. Hence the tail is trivial and all Kolmogorov conditions hold.

Lines 16 and 18 refer to Theorem 1.27, whereas the Markov criterion is Theorem 1.31 in the current TeX. Using a closed inequality before taking the limit also avoids the unjustified strict-inequality monotone-class step on line 44.
