# Chapter 16 · Proposition 16.9.

**Label:** Proposition 16.9.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L469-L472)

**Status:** Solved

For $f\in F^*$ and $x\in E$, $|(T^*f)(x)|=|f(Tx)|\leq\|f\|\|T\|\|x\|$. Thus $T^*$ is bounded and $\|T^*\|\leq\|T\|$. Conversely the dual norm formula from Corollary 14.11 gives

$$\|Tx\|=\sup_{\|f\|\leq1}|f(Tx)|=\sup_{\|f\|\leq1}|(T^*f)(x)|\leq\|T^*\|\|x\|.$$

Taking the supremum over the unit ball gives equality. Proposition 16.8 proves linearity and injectivity, hence an isometric isomorphism onto the image in $\mathcal L(F^*,E^*)$. For $E=F$ the same proposition gives $(ST)^*=T^*S^*$ and $(1_E)^*=1_{E^*}$. The image is therefore a unital subalgebra, closed because the domain operator space is complete and the map is isometric. This is the stated algebra anti-isomorphism onto its image.
