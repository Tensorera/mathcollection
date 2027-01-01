# Proposition 21.12. — Automorphisms and bounded-variable elementarity

**Label:** Proposition 21.12.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L125)

**Status:** Solved

Induct on formulas using at most $m$ distinct variables, with assignments from $B$. Atomic formulas agree because $\mathfrak B$ is a substructure and term values agree by 19.5. Boolean operations preserve agreement.

For an existential formula $\exists v_i\psi$, a witness from $B$ transfers to $\mathfrak A$ by induction. Conversely suppose there is a witness $a\in A$. The values of the remaining free variables form a set $X\subseteq B$ of size at most $m-1$. If $a\in B$, induction applies immediately. Otherwise choose the assumed automorphism fixing $X$ pointwise and taking $a$ into $B$. Invariance under this automorphism proves that the image is still a witness to the matrix in $\mathfrak A$. The induction hypothesis transfers the matrix to $\mathfrak B$. Universal quantification follows by negation, or by moving a counterexample in the same manner.

When $m=0$ there are no quantified-variable cases. Thus the claimed agreement holds for all indicated formulas, proving $\mathfrak B\preccurlyeq_m\mathfrak A$.
