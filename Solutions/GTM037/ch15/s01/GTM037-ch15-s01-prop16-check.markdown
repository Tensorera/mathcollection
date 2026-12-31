# Proposition 15.16. — Effective interpretations

**Label:** Proposition 15.16.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L168)

**Status:** Solved

Write $t(\theta)=\theta^{\mathfrak A}$ for the effective translation and $M^*$ for the interpreted structure in a model $M$ of $\Delta$. Proposition 11.45 gives $M\models t(\theta)$ iff $M^*\models\theta$.

**(i)** For any consistent extension $T$ of $\Delta$, let $U=\{\theta:T\models t(\theta)\}$ on old-language sentences. It is precisely the common theory of the structures $M^*$ for $M\models T$. Thus it is consistent, deductively closed and contains $\Gamma$. If $T$ were decidable then membership in $U$ would be decidable by translation. Essential undecidability of $\Gamma$ rules this out.

**(ii)** If $\theta\in\Gamma$, its translation belongs to $\Delta$. If $\neg\theta\in\Gamma$, the negation of its translation belongs to $\Delta$, because translation commutes with negation. These are the two preimage inclusions required by 6.25. The target sets are disjoint by consistency, giving inseparability of $\Delta$.

**(iii)** Under the model-lifting hypothesis, if $t(\theta)\in\Delta$ then every model of $\Gamma$ is an interpreted model of some model of $\Delta$ and therefore satisfies $\theta$. Thus $\theta\in\Gamma$ iff $t(\theta)\in\Delta$. This recursive reduction proves the claim.

**(iv)** The printed implication repeats $\Delta$ on both sides. The intended assertion is that finite inseparability of $\Gamma$ implies finite inseparability of $\Delta$ under finite model lifting. A guard makes the validity argument precise. For each $\theta$ let $D_\theta$ assert nonemptiness of the interpreted domain and closure under just the finitely many interpreting operations occurring in $\theta$. These conditions are effective and hold in every $\Delta$-model. Any structure satisfying them has a well-defined interpreted reduct for the finite vocabulary of $\theta$. Hence $\models\theta$ implies $\models D_\theta\to t(\theta)$. If a finite $\Gamma$-model falsifies $\theta$, its finite lift satisfies $D_\theta$ and falsifies $t(\theta)$. The guarded translation therefore maps both sides of the finite-inseparability pair as required by 6.25. This also avoids assuming that an arbitrary structure outside $\Delta$ already has a nonempty closed interpreted domain.
