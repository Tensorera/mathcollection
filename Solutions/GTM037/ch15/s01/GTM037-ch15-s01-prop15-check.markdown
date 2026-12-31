# Proposition 15.15. — Effective definitional expansions

**Label:** Proposition 15.15.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L134)

**Status:** Solved

Let $E(\theta)$ be the effective old-language elimination of an expanded sentence $\theta$. Theorems 11.30–11.31 give $\Gamma'\models\theta\leftrightarrow E(\theta)$ and ensure that each model of $\Gamma$ has its definitional expansion, on the same domain, to a model of $\Gamma'$.

**(i)** Consequently $\theta\in\Gamma'$ iff $E(\theta)\in\Gamma$. Conversely membership in $\Gamma$ is membership of the same old sentence in $\Gamma'$. Both reductions are effective.

**(ii)** Upward transfer follows by restricting each consistent extension to the old language. Conversely if $T\supseteq\Gamma$ is consistent and decidable, expand its models by the same definitions. The resulting theory extends $\Gamma'$, is consistent and decides $\theta$ by testing $E(\theta)\in T$. Thus essential undecidability transfers in both directions. Inconsistent base theories yield inconsistent definitional expansions and neither is essentially undecidable.

**(iii)** Inclusion of old sentences maps the original theorem/refutation pair into the expanded pair. Elimination maps the expanded pair into the original pair because it preserves both truth and falsity in corresponding models. Apply 6.25 to these effective maps, using consistency whenever a pair is inseparable.

**(iv)** A finite old model expands on its existing domain. Hence inclusion preserves both logical validity and existence of a finite countermodel, giving upward transfer. For the reverse direction plain elimination only guarantees equivalence over the theory, so include a guard. For the finitely many definitions used in eliminating $\theta$, let $D_\theta$ be the conjunction of the old-language existence and uniqueness conditions for their operation definitions, including dependencies. Relation definitions need no guard. This finite conjunction is effective, and $\Gamma\models D_\theta$. Every old structure satisfying $D_\theta$ admits the required partial definitional expansion, sufficient to evaluate $\theta$. Therefore logical validity of $\theta$ implies logical validity of $D_\theta\to E(\theta)$. A finite $\Gamma'$-model falsifying $\theta$ has a finite $\Gamma$-reduct satisfying $D_\theta$ and falsifying $E(\theta)$. The guarded map transfers the expanded finite-inseparability pair to the original one by 6.25. The input sentences in the printed reverse-direction display must belong to the expanded language.
