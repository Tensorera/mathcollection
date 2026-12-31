# Definition 10.56. — Well-formedness of bound substitution

**Label:** Definition 10.56.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L980)

**Status:** Solved

Traverse the original formula with a flag indicating whether a quantifier on $\alpha$ is currently in scope. Initially it is false. In argument terms replace a leaf $\alpha$ by $\beta$ exactly when the flag is true. Retain all other leaves and operation symbols. Term induction shows that the result is always a term.

Retain each atomic predicate or equality and each Boolean connective, applying the same procedure to its arguments or children. At $\forall\gamma\psi$ change the declaration variable to $\beta$ if $\gamma=\alpha$, otherwise retain $\gamma$. Process the body with the incoming flag or the condition $\gamma=\alpha$. Returning from this child restores the incoming flag. This accounts for declaration occurrences themselves under 10.41. Induction on the tree proves that each output is a formula and that exactly the originally bound occurrences of $\alpha$ have changed. Coincidences involving $\beta$ can change binding relationships but preserve well-formedness.
