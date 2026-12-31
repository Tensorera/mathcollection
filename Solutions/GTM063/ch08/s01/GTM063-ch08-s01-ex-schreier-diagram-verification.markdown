# GTM063 · 8.1 · Verification of the twelve-vertex Schreier diagram

- **Label:** Verification of the twelve-vertex Schreier diagram
- **Statement:** [Diagram check](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch08-s01-cayley-and-schreier-diagrams.tex#L124) and [permutation description](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch08-s01-cayley-and-schreier-diagrams.tex#L138)
- **Status:** Solved

Read products in walk order, first $b$ then $a$ for $ba$. The given permutations are

$$a=(1\ 2)(3\ 6)(4\ 7)(5\ 8)(9\ 11)(10\ 12),\qquad b=(2\ 3\ 4\ 5\ 6)(7\ 8\ 9\ 10\ 11).$$

They act bijectively, so both colours are regular. The cycle types give $a^2=b^5=1$. Direct composition yields

$$ba=(1\ 2\ 6)(3\ 7\ 5)(4\ 8\ 11)(9\ 12\ 10),$$

which verifies $(ba)^3=1$ at every vertex. The $b$-loop at 1 is present, and the final loop at 12 is forced because the first five steps of $(ab^{-1})^3$ return 12 to itself. This relation follows from $(ba)^3=1$ by inversion and conjugacy, using $a=a^{-1}$.

The action is transitive, since the $a$ edges connect the two five-cycles to each other and to both fixed points. Thus the stabilizer of 1 contains $B=\langle b\rangle$ and has index 12. The triangle group order formula for $(5,3,2)$ gives order 60, and the displayed permutation of $b$ proves that $|B|=5$. The stabilizer is consequently exactly $B$, verifying that these are its twelve right cosets.
