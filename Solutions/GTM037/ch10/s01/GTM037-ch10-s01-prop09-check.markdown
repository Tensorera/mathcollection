# Proposition 10.9. — Construction of terms

**Label:** Proposition 10.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L217)

**Status:** Solved

Let $C$ consist of the expressions ending a finite construction sequence of the prescribed kind. Every variable has a one-line construction. Given constructions of the arguments of an operation, concatenate them, adjusting references by their starting offsets, and append the operation followed by the argument terms. A nullary operation requires only the last line. Hence $C$ satisfies the closure clauses defining terms, so it contains every term.

Conversely, induction on the line number of a construction shows that every line is a term. The variable case is immediate and the operation case uses its already constructed arguments. Thus $C$ is exactly the term set. In clause (ii) the source changes the arity letter from $m$ to $p$. Both must denote the same arity.
