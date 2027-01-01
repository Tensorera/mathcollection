# Application of Herbrand's theorem — Quantifier interchange

**Label:** Application of Herbrand's theorem

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L859) · [Replacement check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L887)

**Status:** Solved

Fix an assignment $s$ satisfying $\exists\alpha\forall\beta\varphi$. Choose $a$ such that for every $b$ the formula holds at $s[\alpha\mapsto a][\beta\mapsto b]$. Since the variables are distinct these updates commute. Thus for each $b$ the same $a$ witnesses $\exists\alpha\varphi$ at $s[\beta\mapsto b]$. This proves $\forall\beta\exists\alpha\varphi$.

For the auxiliary predicate construction choose $n$ containing the free-variable indices of $\varphi$, and if necessary enlarge it to contain the indices of $\alpha,\beta$. Interpret the new $n$-ary relation on a tuple precisely when $\varphi$ holds at an assignment extending that tuple. Proposition 11.6 makes this well-defined. The defining axiom entails that $\varphi$ and $Rv_0\cdots v_{n-1}$ agree at every assignment, including every assignment obtained by successively varying $\alpha,\beta$. Applying the existential and universal truth clauses to these pointwise equivalences proves $\Gamma\models\psi\leftrightarrow\psi'$. Every old structure has the described expansion, so validity of the auxiliary implication transfers to the original one.
