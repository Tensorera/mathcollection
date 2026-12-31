# Theorem 11.38 — Skolem normal form induction

**Label:** Theorem 11.38

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L755)

**Status:** Solved

Induct on the prenex prefix. A quantifier-free formula is unchanged. A universal quantifier is retained, so universality of the output and equality of its free-variable set follow from induction. For $\exists v_i\theta$, substitute the designated Skolem term $t$ for free $v_i$ in $\theta^s$. This introduces no quantifier and its variables are precisely the free variables of $\exists v_i\theta$. Capture avoidance preserves them. If $v_i$ was absent, no replacement occurs and the same free-variable equality holds. Thus the result is universal with the required free variables.

**(i)** At a universal quantifier apply the induction implication at every modified assignment. At an existential quantifier, truth of $\theta^s[t/v_i]$ implies truth of $\theta^s$ at the value of $t$, hence truth of $\theta$ there by induction. That value witnesses $\exists v_i\theta$.

**(ii)** In a model of the Skolem set the universal step again follows pointwise. At an existential quantifier the Skolem axiom supplies $\theta[t/v_i]$ from $\exists v_i\theta$. Apply induction at the assignment updated to the term value, obtaining $\theta^s[t/v_i]$.

**(iii)** A model of the original theory expanded as in 11.36 satisfies every transformed axiom by (ii), hence its consequences. Conversely (i) makes the reduct of every transformed model a model of the original theory. For an old sentence these two model correspondences give both directions of conservativity, since expansion and reduct preserve old sentences.

**(iv)** Expand a model of $\varphi$ by 11.36 and use (ii). Conversely a model of $\varphi^s$ satisfies $\varphi$ by (i). For formulas already containing Skolem symbols, the expansion argument requires that the witness symbols used for their transformation be fresh relative to the given formula. One may first regard the finite stage containing the formula as the starting language and choose the witness symbols in later stages. With the printed minimal-stage convention the unrestricted claim for arbitrary expanded-language formulas can fail. For example, let $c=S^0_{\exists x P(x)}$ and consider the prenex sentence $\forall y\exists x(P(x)\wedge\neg P(y))$ only after ensuring a genuinely fresh witness for its matrix. The standard satisfiability proof applies directly to old-language formulas and to the fresh-stage formulation.
