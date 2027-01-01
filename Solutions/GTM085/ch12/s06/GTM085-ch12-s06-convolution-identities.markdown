# 12.6.5 (verification of (12.6.5) and (12.6.6))

**Label:** 12.6.5 (verification of (12.6.5) and (12.6.6))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s06-convolutions-of-distributions.tex#L132-L159) · [Translation and differentiation](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L94-L107)

The Fourier transform of convolution is pointwise multiplication. Translation multiplies the $n$th coefficient by $e^{-ina}$, and differentiation multiplies it by $in$. Consequently all three distributions $T_a(F*G)$, $(T_aF)*G$ and $F*(T_aG)$ have coefficient $e^{-ina}\widehat F(n)\widehat G(n)$. Likewise $D(F*G)$, $(DF)*G$ and $F*(DG)$ have coefficient $in\widehat F(n)\widehat G(n)$, including zero at $n=0$. Fourier uniqueness proves both identities.

The same coefficient rule proves bilinearity, commutativity, associativity and distributivity, since these identities hold for scalar products and sums and the relevant sequences have at most polynomial growth. The extra period before $F*DG$ in (12.6.6) is typographical.
