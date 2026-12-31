# Definition 3.1. Tensoring complexes, chain maps and chain homotopies

**Label:** Definition 3.1. Tensoring complexes, chain maps and chain homotopies

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s03-definition-and-basic-properties-of-homology-with-arbitrary-coefficients.tex#L18-L20)

All tensor products are over $\mathbf Z$. Put $d_n=\partial_n\otimes1_G$. On a pure tensor $x\otimes a$, the composite $d_{n-1}d_n$ gives $\partial_{n-1}\partial_nx\otimes a=0$. Since pure tensors generate, this proves the complex identity.

For a chain map $f$, the equality $\partial'f=f\partial$ gives $d'(f\otimes1_G)=(f\otimes1_G)d$ by functoriality of tensor products. Finally if $f-g=\partial'D+D\partial$, then additivity and compatibility with composition give

```math
(f\otimes1_G)-(g\otimes1_G)=d'(D\otimes1_G)+(D\otimes1_G)d.
```

The operator $D\otimes1_G$ has degree one and is therefore the required chain homotopy. None of these arguments needs flatness of $G$.
