# Chapter VII, §4, verification that F is an associative algebra

**Label:** Chapter VII, §4, verification that F is an associative algebra

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch04-the-kronecker-product.tex#L66)

**Status:** Solved

Write $F=\bigoplus_{k\ge0}V^{\otimes k}$ with $V^{\otimes0}=\Phi$. Every element has finitely many nonzero components. Thus for $x,y\in F$, the convolution formula $(xy)_k=\sum_{i+j=k}x_i\otimes y_j$ has finite sums and finitely many nonzero output components. It is bilinear by bilinearity of tensor multiplication.

For another element $z$, the degree-$k$ component of each association is

```math
 ((xy)z)_k=\sum_{i+j+l=k}(x_i\otimes y_j)\otimes z_l
 =\sum_{i+j+l=k}x_i\otimes(y_j\otimes z_l)=(x(yz))_k.
```

The middle equality uses the standard identification of iterated products, which on elementary tensors is concatenation in the same order. The scalar $1$ in degree zero acts as a two-sided identity. Thus $F$ is a unital associative algebra.
