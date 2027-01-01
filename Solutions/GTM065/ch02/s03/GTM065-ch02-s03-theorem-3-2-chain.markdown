# Theorem 3.2 — upper bounds for chains

**Label:** Theorem 3.2 — upper bounds for chains

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s03-cohomology-theory.tex#L42)

The statement that every chain has a maximal element is false. Take $X=\mathbf N$ discrete with its singleton cover and a zero section. The zero lifts on the first $n$ points form a chain with no maximal member. Zorn's lemma requires an upper bound in the partially ordered set.

For a chain $(b_\lambda,S_\lambda)$ put $S=\bigcup_\lambda S_\lambda$. This is a union of members of a locally finite closed cover and therefore closed. Use only those $S_i$ contained in at least one $S_\lambda$. They cover $S$ since each $S_\lambda$ is itself a union of cover members. On each such $S_i$ restrict any corresponding $b_\lambda$. Comparability gives independence and agreement on overlaps. In the closed-set section description preceding Definition 3.1 these are continuous maps into the étalé space. Their pasted map is continuous since the preimage of a closed set is a locally finite union of closed sets in $S$. It is a section lifting $c|_S$ and restricts to every $b_\lambda$ by construction. This gives an upper bound, including the empty lift for the empty chain.

Zorn now gives a maximal pair $(b,S)$. Stalk exactness identifies $\mathcal A$ via $g$ with the kernel sheaf of $h$. This identification persists on restriction to any subspace since the stalks are unchanged. Thus on every closed set, including $X$, a section killed by $h$ comes uniquely from $\mathcal A$, proving left exactness without assuming (3.3).

If $x\notin S$, choose $S_j$ containing $x$ and restrict a local lift from an open cover member containing $S_j$ to obtain $b_j$. On the closed overlap $b-b_j=g(a)$ by the kernel identification. Softness extends $a$ globally, so $b_j+g(a)$ pastes with $b$ to a lift on $S\cup S_j$, contradicting maximality. Hence $S=X$, proving surjectivity and completing (3.3).
