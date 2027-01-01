# GTM063 · 1.5 · Lemma 15 — verification of the sign sum

- **Label:** Lemma 15 — verification of the sign sum
- **Statement:** [§5, line 26](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch01-s05-an-application-of-euler-trails-to-algebra.tex#L26)
- **Status:** Solved

Put $r=m+1-2n\ge1$. A circuit based at $x'$ must begin with the entire new directed path of length $r$ and finish with $yx'$, since returning earlier to $x'$ leaves no unused exit. Between these blocks it must traverse exactly the old edges from $x$ to $y$. Conversely any such trail extends uniquely, including when $x=y$. Number the edges in the order of the initial block, then the original numbering shifted by $r$, then the final edge. Only the middle block contributes inversions, so the signs agree. Any other numbering multiplies every sign by the same permutation sign, preserving the absolute sum. The bijection also handles empty trail families. There are $r$ new vertices and $r+1$ new edges, giving $m+r+1=2(n+r)$.
