# §4.11 — Newton’s formula and the horocycle example

**Label:** §4.11 — Newton’s formula and the horocycle example

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-sequence-entropy.tex#L24-L26)

Set $F_n=\{t_1,\ldots,t_n\}$, $b_{n,r}=|F_n+\{0,\ldots,r-1\}|$ and $a=\lim_{r\to\infty}\limsup_n b_{n,r}/n$. For a finite partition $\alpha$, sampling its length-$r$ block partition amounts to observing $\alpha$ on this union. Each observation conditional on earlier observations costs at least $h(T,\alpha)$ by the infinite-past formula. Thus $h_\Gamma(T)\ge a h(T,\alpha)$ when the rate is positive.

For the upper bound decompose the union into maximal integer intervals. Each has length at least $r$, so the entropy of its observations is at most its length times $h(T,\alpha)+\epsilon$ for all sufficiently large $r$, by ordinary block convergence. The union covers $F_n$. Hence if $a<\infty$, $h_\Gamma(T,\alpha)\le a(h(T,\alpha)+\epsilon)$. Taking suprema proves the formula, with the additional convention that $a=0$ forces every finite partition's sequence rate to vanish even at infinite system entropy. If $a=\infty$ and ordinary entropy is positive the lower bound gives infinity. Thus only zero ordinary entropy with unbounded expansion permits the stated additional information.

For $t_j=2^j$ the expansion is infinite since for fixed $r$ all but finitely many intervals are disjoint. For a product of two identical systems the sequence entropy is twice the original one. Product partitions give the lower bound, and arbitrary finite partitions are approximable in conditional entropy by rectangular grids, whose two marginal contributions are each bounded by the original supremum. Consequently a finite strictly positive value for the horocycle map separates it from its square product. I have not established that geometric estimate here. Line 26 states no specific Hulse criterion to verify.
