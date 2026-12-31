# II§14 Lemma 14.4, subuniverse verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s14-equational-logic-and-fully-invariant-congruences.tex#L32-L42)

**Label:** II§14 Lemma 14.4, subuniverse verification

**Status:** Solved

For $B\subseteq A^2$, closure under the diagonal constants gives reflexivity. Closure under $s$ gives symmetry, and applying $t$ to $(a,b),(b,c)$ gives $(a,c)$, establishing transitivity. Conversely these three relation properties ensure closure under the added constants, $s$ and $t$, since the nonmatching case of $t$ returns its first input.

Closure under the coordinatewise fundamental operations of $\mathbf A^2$ is exactly compatibility of the resulting equivalence relation with operations of $\mathbf A$. Closure under every $e_\sigma$ is precisely invariance under every endomorphism $\sigma$ of $\mathbf A$. Hence the subuniverses of the expanded algebra are exactly the fully invariant congruences, and its generated-subuniverse operator is $\Theta_{\mathrm{FI}}$.

All these operations are finitary, so every generated pair depends on finitely many starting pairs. Moreover one may replace the coordinatewise fundamental operations by the simultaneous action on both coordinates of each unary translation of the original operations. Preservation of these translations by an equivalence relation implies full compatibility by changing the arguments one at a time. Keeping the original $e_\sigma$, diagonal constants, $s$ and $t$ gives the same closed sets with operations of arity at most two. Lemma 4.2 therefore also gives the asserted 2-arity.
