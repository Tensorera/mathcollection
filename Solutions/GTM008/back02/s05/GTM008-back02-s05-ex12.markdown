# 12.

[Problem List, Section 5](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s05-problem-list-section-5.tex#L5) · [Genericity](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch02-generic-sets.tex#L22) · [Filter definition](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch05-partial-order-structures-and-topological-spaces.tex#L18)

**Status:** Solved

For arbitrary $A$ the claim fails. Let $P=\{r,p,q,1\}$ be the diamond with $r<p<1$, $r<q<1$ and $p,q$ incomparable. Put $A=\{P\}$ and $G=\{p,q,1\}$. This is upward closed and compatible, since $r$ is a common lower bound of $p,q$. It meets the only dense set tested by $A$. But the only common lower bound of $p,q$ is missing from $G$, so Definition 5.2 fails.

Under the standard model hypothesis in the remark after Definition 5.2, the proof works. For $p,q\in G$ consider the dense set of conditions either incompatible with $p$, incompatible with $q$, or below both. Density follows by successively refining to meet $p$ and then $q$ whenever possible. A transitive ZF model containing the order contains this dense set, since it contains $p,q$. A member of $G$ meeting it cannot be incompatible with either, so it lies below both. Meeting $P$ gives nonemptiness, and upward closure is already part of genericity. Strong genericity with nonemptiness also suffices directly.
