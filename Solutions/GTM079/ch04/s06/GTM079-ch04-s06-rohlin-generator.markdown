# Theorem 4.19

**Label:** Theorem 4.19

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L110-L124) · [Lebesgue-space definition](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L50-L52)

If $\xi$ is a countable generator of finite entropy, the countable generator formula gives $h(T)=h(T,\xi)\le H(\xi)<\infty$. On a nonatomic Lebesgue probability space such a generator also forces aperiodicity. Indeed if $F_n=\{T^nx=x\}$ had positive measure, the restriction of the full orbit-name partition to $F_n$ would depend only on $n$ symbols and therefore have at most countably many cells. Some cell would have positive measure. The restriction of the generated sigma-algebra could not split that cell, whereas nonatomicity provides a measurable subset of strictly intermediate measure. This contradicts generation modulo zero.

For the sufficiency direction one can invoke Rokhlin's finite-entropy generator theorem for an aperiodic invertible probability-preserving transformation of a standard nonatomic probability space with finite entropy. The hypotheses of aperiodicity exclude positive-mass atoms on a Lebesgue space, since the orbit of such an atom consists of equally weighted atoms and must be finite. Thus the quoted existence conclusion applies in the aperiodic case.

**Source defect.** Excluding only spaces isomorphic to a finite set does not establish necessity of aperiodicity. Let $X=\mathbb N_{\ge1}$ with all subsets measurable, $m(\{j\})=2^{-j}$ and $T=I$. This is a countably infinite atomic Lebesgue space, not isomorphic modulo zero to a finite space. Its singleton partition generates the whole algebra and has entropy $\sum_{j\ge1}j2^{-j}\log2=2\log2$. Every block of any finite partition equals the original partition, so $h(I)=0$. Yet every point is fixed. The unrestricted equivalence on line 122 is false. The nonatomic version and the finite-entropy necessity above describe what can be concluded.
