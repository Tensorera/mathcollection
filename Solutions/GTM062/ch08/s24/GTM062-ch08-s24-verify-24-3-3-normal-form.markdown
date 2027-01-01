# 24.3.3. Theorem (A. I. Mal'cev). Boolean normal form.

**Label:** 24.3.3. Theorem (A. I. Mal'cev). Boolean normal form.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-the-local-theorems.tex#L117)

**Status:** Solved

After fixing the outer predicate variables, treat each of the finitely many object-universal constituent statements as a propositional variable. For each truth assignment making the Boolean matrix false, form a clause containing the positive literal for every variable assigned false and the negative literal for every variable assigned true. This clause fails exactly on that assignment. The conjunction of all such clauses therefore has precisely the same truth table as the matrix. If there are no failing assignments, the matrix is a tautology.

Substitute the constituent statements back for the variables. Each clause is a disjunction of positive object-universal statements, their negations, or both. These are precisely the three forms in (4). A conjunction holds locally or globally exactly when every conjunct holds there, justifying the reduction to the individual clauses.
