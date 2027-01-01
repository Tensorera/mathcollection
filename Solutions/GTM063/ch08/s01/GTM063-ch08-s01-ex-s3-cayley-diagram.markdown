# GTM063 · 8.1 · Verification of the Cayley diagram of S₃

- **Label:** Verification of the Cayley diagram of S₃
- **Statement:** [Cayley diagram check](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch08-s01-cayley-and-schreier-diagrams.tex#L38)
- **Status:** Solved

Use the six names $a^i,a^ib$ for $i\in\mathbb Z/3$. From $(ab)^2=1$ we get $ba=a^{-1}b$, so every word reduces to one of these names. They are distinct because $a=(123)$ and $b=(12)$ satisfy the relations and generate six permutations.

Right multiplication by $a$ increases $i$ by one on the first row and decreases it by one on the second. Right multiplication by $b$ exchanges rows at the same index. Each colour thus gives one incoming and one outgoing edge at each vertex. Three $a$ steps or two $b$ steps return to the start. An $ab$ step changes rows and the next $ab$ step undoes the index change and restores the row. This checks all defining walks everywhere and identifies the two oppositely oriented triangles joined by a matching with the required Cayley diagram.
