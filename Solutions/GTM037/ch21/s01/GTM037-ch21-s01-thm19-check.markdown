# Theorem 21.19. — Deciding the theory of one equivalence relation

**Label:** Theorem 21.19.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L202)

**Status:** Solved

For an input sentence $\varphi$ compute $m$, the larger of one and the number of distinct variables occurring in it. If $\varphi$ is a consequence of the equivalence axioms, it holds in every $m$-basic model. Conversely, if it fails in some equivalence structure, 21.18 supplies an $m$-basic substructure agreeing on $\varphi$, so it fails in an $m$-basic model.

Enumerate all nonzero vectors $(c_1,\ldots,c_m)$ with entries in $\{0,\ldots,m\}$. For each build the finite model with $c_n$ classes of size $n$. Lemma 21.15 shows that these exhaust the possibilities up to isomorphism and contain at most $m^2(m+1)/2$ elements each. Evaluate the sentence recursively in each finite model. Accept precisely when every evaluation is true. The procedure terminates and the preceding equivalence proves its correctness.
