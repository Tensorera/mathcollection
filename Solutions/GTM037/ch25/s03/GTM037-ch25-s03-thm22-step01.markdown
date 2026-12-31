# Theorem 25.22, assertion (1) — Positive formulas with assignments

**Label:** (1)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s03-positive-sentences.tex#L40)

**Status:** Solved

For a surjective homomorphism $f:A\to B$, term induction gives $t^B(f\circ x)=f(t^A(x))$. This preserves equations and, by relation preservation, atomic relation formulas. In the source's relation calculation all terms evaluated at $f\circ x$ have superscript $B$.

Assume the implication for the immediate subformulas. For a conjunction transfer both true conjuncts, and for a disjunction transfer one true disjunct. For $\exists v_i\,\theta$ choose a witness $a$ in $A$ and transfer $\theta$ at the modified assignment using $f\circ x_a^i=(f\circ x)_{f(a)}^i$. For $\forall v_i\,\theta$ take arbitrary $b\in B$, choose $a$ with $f(a)=b$, and apply the same identity. The resulting truth for every $b$ proves the universal case. These are all the constructors in 25.18.
