# Section 8.5, Theorem 8.35 evolution verification

**Label:** Section 8.5, Theorem 8.35 evolution verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch08-s05-analytic-vectors-and-tensor-products-of-self-adjoint-operators.tex#L320) · [Theorem 8.35](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch08-s05-analytic-vectors-and-tensor-products-of-self-adjoint-operators.tex#L302)

The displayed candidate in the proof has a transcription error. The sum there has initial value $2f\otimes g$. The required function is $u(t)=e^{itT_1}f\otimes e^{itT_2}g$. Each group preserves its generator domain, so $u(t)\in D(B)$ for $f\in D(T_1)$ and $g\in D(T_2)$. The product rule for the continuous bilinear tensor map gives

```math
u'(t)=iT_1e^{itT_1}f\otimes e^{itT_2}g+i e^{itT_1}f\otimes T_2e^{itT_2}g=i\overline B u(t).
```

Also $u(0)=f\otimes g$. Differentiating $e^{-it\overline B}u(t)$ gives zero, proving uniqueness and the asserted equality on simple domain tensors. Their span is dense and both operators are unitary, so equality extends to the completed tensor product.
