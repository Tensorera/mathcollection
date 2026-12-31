# §8.3 Denker’s criterion

**Label:** §8.3 Denker’s criterion

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L18)

Read the sequence as $\{\alpha_n\}_{n\geq1}$ and the sum as an infinite series. Here is the sufficiency direction. Put $\mathcal U_k=\bigvee_{i=1}^k\alpha_i$ and $b_i=h(T,\alpha_i)$. Cover subadditivity gives $h(T,\mathcal U_k)\leq\sum_i b_i$, so the assumed limit $H=h(T)$ is finite.

For each $n$ take a smallest subcover of $\mathcal U_n^n$ only to determine its covering number. Instead of choosing representatives of that subcover, choose a maximal set $E_n$ no two of whose points belong to a common member of $\mathcal U_n^n$. Such sets alone need not realize the covering number. To avoid that issue use the local variational principle for a finite open cover, which gives an invariant $\nu_n$ with $h_{\nu_n}^-(T,\mathcal U_n)=h(T,\mathcal U_n)$. Here $h_\nu^-$ is the infimum over $r$ of $r^{-1}H_\nu(\mathcal U^r)$, with cover entropy the infimum over refining partitions. For a fixed finite open cover this function is upper semicontinuous. Indeed at a given measure approximate a refining partition by compact cores inside its assigned open sets, enlarge the cores to disjoint continuity neighborhoods within those sets, then partition the small remainder by a finite continuity-ball refinement. Equivalently one can assign each remaining ball to an original cover member and merge by member, keeping the number of atoms bounded. This approximates the infimum by continuity partitions. Taking the infimum over block lengths preserves upper semicontinuity.

Joining refining partitions shows subadditivity under joins, and $h_\nu^-(T,\alpha_i)\leq b_i$ by disjointifying minimal block subcovers. Thus for $n\geq k$, $h_{\nu_n}^-(T,\mathcal U_k)\geq h(T,\mathcal U_n)-\sum_{i>k}b_i$. Take a weak limit along a subsequence and use upper semicontinuity. The limit $\nu$ has $h_\nu(T)\geq h_\nu^-(T,\mathcal U_k)\geq H-\sum_{i>k}b_i$ for every $k$, hence maximizes entropy. This argument invokes the local variational principle. The converse construction of summable covers from a maximizing measure remains unresolved here.
