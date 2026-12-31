# Theorem 21.27. — Equivalent forms of model completeness

**Label:** Theorem 21.27.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L286)

**Status:** Solved

**(i) implies (ii).** A model of $\Gamma$ together with the ordinary diagram of $\mathfrak A$ gives an embedding of $\mathfrak A$ by 19.10. Its image is a model of $\Gamma$, so model completeness makes the embedding elementary. Consequently the named target agrees on every sentence with the canonical named expansion of $\mathfrak A$. Proposition 19.2 gives completeness of the enlarged theory.

**(ii) implies (iii).** For $\mathfrak A\subseteq\mathfrak B$ name all elements of $A$. Both named structures satisfy $\Gamma$ together with the diagram of $\mathfrak A$, by 19.9. Completeness gives agreement on sentences obtained by naming the parameters of the universal formula. The second structure in the premise of (iii) should be $\mathfrak B$.

**(iii) implies (iv).** First note that every existential formula transfers downward between models of $\Gamma$, by applying (iii) to its universal negation. We show that every existential formula $\rho(\vec x)$ has a universal equivalent modulo $\Gamma$. Name the free variables by fresh constants and write the resulting sentence as $\rho'$. Let $U$ consist of all universal consequences of $\Gamma\cup\{\rho'\}$ in this expanded language. Suppose $\mathfrak A'\models\Gamma\cup U\cup\{\neg\rho'\}$. Its ordinary diagram $D$ together with $\Gamma\cup\{\rho'\}$ is inconsistent. Otherwise the diagram embedding into a model of $\rho'$ would transfer $\rho'$ downward to $\mathfrak A'$. The transfer property with names follows by treating those constants as parameters.

Thus $\Gamma\cup D\models\neg\rho'$. Lemma 21.24 gives an existential sentence $\theta$ true in $\mathfrak A'$ with $\Gamma\models\theta\to\neg\rho'$. The universal equivalent of $\neg\theta$ belongs to $U$, a contradiction. Hence $\Gamma\cup U\models\rho'$. Compactness supplies a finite conjunction of members of $U$ equivalent to $\rho'$ modulo $\Gamma$. Use 21.21 to obtain universal form and replace the new names by their original free variables. Missing free variables can be restored by conjoining their reflexive equalities.

Now induct on arbitrary formulas. Atomic formulas already have universal form. Conjunction, disjunction and universal quantification preserve universal form up to equivalence by 21.21. Negating a universal form yields an existential form, which the preceding argument converts to universal form. Existential quantification follows by negation and universal quantification. This proves (iv).

**(iv) implies (i).** A formula true in the larger model on parameters from the smaller has a universal equivalent, which transfers downward by 21.23. Applying this to negations gives the reverse direction, proving elementarity.

**(i) implies (v).** Elementary inclusion preserves all formulas in both directions, including primitive formulas.

**(v) implies (iii).** Every existential formula is equivalent to a finite disjunction of primitive formulas. Put its quantifier-free matrix in disjunctive normal form and distribute the existential quantifiers over the disjunction. In each conjunct introduce a fresh variable for each nonvariable subterm, working from the innermost applications outward. Add the corresponding equations $O(\vec y)=z$ and replace the term occurrences by their variables. For a negative literal keep the negation on the resulting relation or equality and retain the defining equations positively. The equations uniquely determine the added witnesses, so existentially binding them preserves equivalence. This verifies the flattening identities at line 342, with variable equality included among the allowed literals. Condition (v) now transfers every existential formula downward. Taking contrapositives for the negations of universal formulas gives (iii). All five conditions are equivalent.
