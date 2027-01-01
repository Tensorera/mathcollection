# GTM063 · 8.1 · Theorem 3 — Reidemeister–Schreier rewriting

- **Label:** Theorem 3 — Reidemeister–Schreier rewriting
- **Statement:** [Proof completion prompt](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch08-s01-cayley-and-schreier-diagrams.tex#L170)
- **Status:** Solved

Let $A=\langle S\mid R_\mu\rangle$ and root the coset graph at $B$. Choose a spanning tree and write $t_i$ for the word along its unique path from the root to $i$, using inverse letters for reverse traversals. For an edge $e:i\xrightarrow{c}j$ put $h_e=t_i c t_j^{-1}$. Its value belongs to $B$ because $Bt_ic=Bt_j$. Tree edges give the identity, and reverse traversals contribute inverses. Keep a formal symbol for each non-tree edge with its chosen orientation. An inverse traversal of a generator edge is distinct from any separately drawn generator edge of opposite direction unless explicitly identified by a relation.

Rewrite a walk by multiplying its edge symbols, suppressing tree edges. Substituting the $h_e$ telescopes to $t_iwt_j^{-1}$ for a walk labelled $w$ from $i$ to $j$. In particular every element of $B$ is obtained from a based loop, so the symbols generate $B$. Each lifted defining word $R_\mu$ at vertex $i$ is closed and rewrites to a relation because $t_iR_\mu t_i^{-1}=1$ in $A$.

For completeness take a word in the symbols mapping to 1. Expand each symbol into its based tree path, chord and return tree path. The resulting loop has label trivial in $A$, so in the free group it is a product of conjugates $uR_\mu^{\pm1}u^{-1}$ up to free cancellations. Starting at the root, each conjugate travels to some $i$, traverses the lifted relator or its inverse and retraces its approach. Its rewritten word is a conjugate of the corresponding $R_\mu^i$ or its inverse. Free cancellations give inverse edge cancellations under rewriting. Rewriting the original expanded loop returns exactly the initial symbol word. Hence all kernel words are in the normal closure of the listed relations. This proves the presentation with tree symbols understood as 1.
