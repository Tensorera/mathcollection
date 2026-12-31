# GTM027 · Chapter 6 · Q

- **Statement:** [ch06-ex01-problems.tex, Q](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch06-ex01-problems.tex)
- **Status:** Solved

(a) Inversion interchanges left and right relations, giving a uniform isomorphism between these structures and preserving their join. Left translations preserve left differences and right translations preserve right differences. Finite intersection bases show that being Cauchy for the join means being Cauchy for both. All topologies agree, so left completeness implies join completeness, and conversely when inversion preserves left Cauchy nets, equivalently when both classes agree by involutivity.

Even for the join, multiplication need not be uniformly continuous. In the affine group 6.O(d) compare $(x,e)$ and $(x,g)$ for arbitrarily small nontrivial dilations $g$. Their products have right difference $xg^{-1}x^{-1}$ with arbitrarily large translation part by choice of $x$.

(b) First, products of two-sided Cauchy nets on a common index set are two-sided Cauchy. For $a_i b_i$ the left difference is

```math
b_i^{-1}(a_i^{-1}a_j)b_i\,(b_i^{-1}b_j).
```

Given a target neighborhood choose symmetric $V$ with $V^4$ inside it. Eventually $b_i=b_k v_i$ for one fixed late $k$ and $v_i\in V$. Further out $b_k^{-1}(a_i^{-1}a_j)b_k\in V$ by continuity of fixed conjugation, and $b_i^{-1}b_j\in V$, giving the bound. Apply the same proof to inverse products for right differences.

For $(a,b)\in H^2$ take a net of pairs in $G^2$ approaching it. Products converge in complete $H$ by the preceding argument. The limit is independent of the net since interleaving two approximations on their product index with a free two-valued selector (order ignoring selector) still gives a convergent input and Cauchy output. This defines multiplication. It is continuous since at each pair and for any closed neighborhood of its value some open neighborhood of the pair maps on the dense domain into that closed set (otherwise choose a violating net). All extended values there remain inside by closure. Closed neighborhoods form a base by regularity. Inversion extends by uniform continuity. The group identities follow on dense powers of $G$ and hence everywhere by Hausdorffness, which also gives uniqueness.

The resulting two-sided uniformity restricts to the original on $G$ by the subspace topology. Two compatible uniformities agreeing on a dense subset coincide. Indeed each entourage of one contains a closed entourage by shrinking to a symmetric triple root and taking closure. Its trace contains the trace of an open entourage of the other, which by density lies wholly inside the closed entourage. Reverse roles for equality.

(c) If Cauchy classes agree, a right Cauchy net in the group completion from (b) can be approximated termwise by elements of $G$ with errors tending to identity on both sides (index also by shrinking two-sided entourages and use density). The approximating net is right Cauchy by triple composition, hence two-sided Cauchy and convergent. Vanishing errors give the same limit for the original net. This makes the completion right complete and therefore a right completion. Conversely in any right complete group extension, right Cauchy nets converge there, hence are also left Cauchy, and inversion gives the converse.

In the example sup distance is right invariant by surjectivity. Composition is continuous by uniform continuity of the fixed outer limit map and the sup estimate. Inversion is continuous since $f_n\to f$ with $f$ a homeomorphism gives $f^{-1}f_n\to\mathrm{id}$ uniformly, equivalent by right invariance to convergence of inverses. Put $u(t)=\max(0,2t-1)$ and $f_n=(1-1/n)u+t/n$ for $n\ge1$ (pointwise in $t$). These increasing homeomorphisms converge uniformly to noninjective $u$. The printed assertion that their inverses are not left Cauchy contradicts (a). They **are** left Cauchy but cannot be right Cauchy, since uniform convergence of the inverses to a continuous map would give a two-sided inverse of $u$ by passage to compositions. Thus the original sequence is not left Cauchy. For any two-sided Cauchy sequence both maps and inverses converge uniformly by completeness of continuous interval-valued maps, and the limits are mutual inverses. This proves completeness for the sum metric.

(d) Right invariance makes the first metric generate the right uniformity and the inverse term the left. Their sum generates the join by comparing each summand with the sum and bounding the sum by twice the maximum. Thus two-sided completeness gives complete metrizability. Conversely in the metric completion for this sum, a completely metrizable $G$ is a dense $G_\delta$ by 6.K. By (b) this completion is a group. Each translate of $G$ is also dense $G_\delta$, hence intersects $G$ by Baire in the complete metric completion. Thus every coset equals $G$ and the completion adds nothing. Under equality of Cauchy sequences each right Cauchy sequence is now two-sided Cauchy and converges, giving completeness of every compatible right-invariant metric.
