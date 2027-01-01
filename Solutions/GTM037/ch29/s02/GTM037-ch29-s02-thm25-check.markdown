# Theorem 29.25. — Enumerability of validity with Hilbert choice

**Label:** Theorem 29.25.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s02-the-hilbert-epsilon-operator.tex#L66)

**Status:** Solved

Use the effective translation of 29.23. For each Skolem function $S_\theta(\bar y)$ for $\exists x\,\theta(x,\bar y)$ require the universal closures of $\exists x\,\theta\to\theta(S_\theta(\bar y),\bar y)$ and $\neg\exists x\,\theta\to S_\theta(\bar y)=O$. For each pair of matrices require equal output whenever their unary sections coincide, universally quantifying their independently renamed parameter lists. This is the extensionality scheme in the source. Call the resulting recursive collection $T$. The explicit empty-set axiom is needed if the invoked Skolem set contains only witness implications, since extensionality alone forces a common default but does not identify it with $O$.

Given a choice structure, expand it stage by stage, interpreting every new Skolem function by applying the same choice function to the subset defined at the preceding stage, with default $O$ on the empty set. This satisfies all of $T$, including comparisons between stages, and 29.24 gives the translation equivalence. For this direction assigning arbitrary defaults to unused symbols as in 29.23 would not in general satisfy all witness axioms.

Conversely in a model of $T$ define a choice on each nonempty subset represented by a unary section of a Skolem matrix by taking its Skolem value. Extensionality makes this independent of the representation, and the witness implication ensures membership. Extend to all other nonempty subsets by an arbitrary choice function. The empty-set axiom supplies the required default. Simultaneous induction now identifies the values of translated terms and truth of translated formulas with the choice semantics. Thus $\models\varphi$ iff $T\models\varphi^*$. Enumerate first-order proofs from this effective axiom collection and dovetail the searches for the translations of all choice sentences. Completeness and the equivalence give exactly the valid codes.
