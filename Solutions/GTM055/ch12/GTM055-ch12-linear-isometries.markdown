# Chapter 12 · Linear isometries

**Label:** it is easily seen that a linear transformation V of E into F is an isometry of the metric space E into the metric space F if and only if $V$ preserves norms

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L656-L670)

**Status:** Solved

If $V$ preserves distances, then $V0=0$ by linearity, so $\|Vx\|=\|Vx-V0\|=\|x\|$. Conversely preservation of norms gives $\|Vx-Vy\|=\|V(x-y)\|=\|x-y\|$. This implies injectivity. A surjective linear isometry has a linear inverse preserving norms by applying the identity to the preimage of each vector. Compositions also preserve norms and surjectivity, and the identity has both properties. Thus isometric isomorphism is an equivalence relation. Both directions of a surjective linear isometry are bounded, giving a normed-space equivalence.

The bilateral shift is onto since shifting in the opposite direction gives its inverse. Both shifts preserve the respective norms by reindexing, but the unilateral shift has initial coordinate zero in every output and therefore misses $e_0$.
