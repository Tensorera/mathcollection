# Proposition 15.17. — Finite interpretation guards

**Label:** Proposition 15.17.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L207)

**Status:** Solved

Let $D$ be the conjunction of the finite set $\Gamma'$, using truth for the empty conjunction. Map each old sentence $\theta$ to $D\to\theta^{\mathfrak A}$. This coding map is recursive by effectiveness of the interpretation and finiteness of the fixed guard. Extend it arbitrarily outside sentence codes.

If $\theta$ is logically valid, take any target structure. If it fails $D$ the translated implication is true. If it satisfies $D$, the syntactical structure supplies a genuine interpreted old-language structure. That structure satisfies $\theta$, so 11.45 gives truth of the translated consequent. Thus the implication is logically valid.

If a finite model of $\Gamma$ falsifies $\theta$, the stated hypothesis supplies a finite model of $\Delta\cup\Gamma'$ whose interpretation is that model. This lift satisfies $D$ and falsifies $\theta^{\mathfrak A}$, so it falsifies the implication. The map consequently preserves both logical validities and the indicated finite-countermodel sets. By 6.25 finite inseparability transfers from $\Gamma$ to $\Delta$.
