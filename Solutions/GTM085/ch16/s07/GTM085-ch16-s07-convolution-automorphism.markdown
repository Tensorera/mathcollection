# 16.7.1 (the convolution algebra automorphism)

**Label:** 16.7.1 (the convolution algebra automorphism)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L12)

Let $Sf(x)=e^{inx}f(\zeta(x))$. A continuous group automorphism preserves normalized Haar measure, because its pushforward is again a translation-invariant probability measure. Substituting $z=\zeta(y)$ and using the character identity gives

$$(Sf*Sg)(x)=e^{inx}\int f(\zeta(x)-\zeta(y))g(\zeta(y))\,dm(y)=e^{inx}(f*g)(\zeta(x)).$$

Thus $Sf*Sg=S(f*g)$. The map is linear and its inverse is $S^{-1}h(x)=e^{-in\zeta^{-1}(x)}h(\zeta^{-1}(x))$, where the exponential means evaluation of the character $e_{-n}$ at $\zeta^{-1}(x)$. Both maps preserve the stated function spaces. This proves that $S$ is an algebra automorphism.
