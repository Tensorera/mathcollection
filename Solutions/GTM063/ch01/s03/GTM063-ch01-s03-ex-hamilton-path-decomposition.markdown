# GTM063 · 1.3 · Figure I.11 — Hamilton path decomposition

- **Label:** Figure I.11 — Hamilton path decomposition
- **Statement:** [§3, line 42](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch01-s03-hamilton-cycles-and-euler-circuits.tex#L42)
- **Status:** Solved

Write $n=2m+1$ and label the old vertices by residues modulo $2m$. For $0\le i<m$ take the path beginning at $i$, followed by $i-j,i+j$ for $j=1,\ldots,m-1$ in that order, and ending at $i-m$. The offsets are a complete residue system. Its consecutive pairs have alternating sums $2i-1,2i$ modulo $2m$, with $m$ pairs of the former type and $m-1$ of the latter. These exhaust the distinct unordered pairs with those sums, since $a\mapsto s-a$ has no fixed points for odd $s$ and two for even $s$. As $i$ varies, each sum occurs in exactly one path. Thus every edge occurs once. The endpoints $i,i-m$ cover all vertices exactly once, so adjoining the new vertex to both ends of every path uses each new edge once as well. This includes $m=1$.
