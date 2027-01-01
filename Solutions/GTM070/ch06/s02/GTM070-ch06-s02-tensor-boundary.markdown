# Definition 2.1. Verification that the tensor-product boundary squares to zero

**Label:** Definition 2.1. Verification that the tensor-product boundary squares to zero

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s02-the-product-of-cw-complexes-and-the-tensor-product-of-chain-complexes.tex#L74-L90)

For homogeneous $u\in C'_p$ and $v\in C''_q$, expand the boundary twice, remembering that $\partial'u$ has degree $p-1$. This gives

```math
\begin{aligned}
\partial^2(u\otimes v)&=(\partial')^2u\otimes v+(-1)^{p-1}\partial'u\otimes\partial''v\\
&\quad+(-1)^p\partial'u\otimes\partial''v+(-1)^{2p}u\otimes(\partial'')^2v\\
&=0.
\end{aligned}
```

The outside terms vanish by the two complex identities and the mixed coefficients cancel. The boundary formula is bilinear in each fixed bidegree, so it defines a homomorphism on the tensor product and hence on the direct sum. Homogeneous pure tensors generate this sum, proving the identity in every degree.
