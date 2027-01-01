# Corollary 30.14 — Compactness below the product threshold

**Label:** Corollary 30.14.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/part11-s01-cardinality-quantifiers.tex#L89)

**Status:** Solved

Suppose $|\Gamma|<\pi m$ and every finite subset has a model. If $\Gamma$ is finite this already settles the claim. Otherwise take $I=[\Gamma]^{<\omega}$, which has cardinality $|\Gamma|<\pi m$, and choose $A_s\models_m s$ for each $s\in I$. The cones $C_\theta=\{s:\theta\in s\}$ have the finite intersection property, since any finite list belongs together to one finite fragment. Extend their generated filter to an ultrafilter $F$.

For every $\theta\in\Gamma$ its factor truth set contains $C_\theta$, hence belongs to $F$. Theorem 30.13 yields $\prod_s A_s/F\models_m\theta$ simultaneously for all $\theta\in\Gamma$. When $\pi m=\aleph_0$ the statement reduces to the finite case, although Definition 30.12 formally stipulates a strict inequality between the two compactness parameters.
