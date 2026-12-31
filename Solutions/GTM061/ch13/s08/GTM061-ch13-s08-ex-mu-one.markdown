# Chapter XIII, §8, verification that μ₁ is a chain map

**Label:** Chapter XIII, §8, verification that μ₁ is a chain map

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch05-s08-multiplicative-properties-of-the-leray-serre-spectral-sequence.tex#L183)

**Status:** Solved

Represent $u\in E_1^{p,q}$ and $v\in E_1^{s,t}$ by relative cocycles on the two successive stages and extend their representatives to the next stages. The first differentials are represented by their coboundaries there, modulo the earlier filtration stages. The product representative on the product filtration is their exterior product, extended by the excision defining $\mu_1$.

The ordinary cochain Leibniz identity gives $d(a\times b)=da\times b+(-1)^{p+q}a\times db$. Passing to the next filtration quotient retains precisely the pieces over the pairs of indices $(p+1,s)$ and $(p,s+1)$. Restrictions to all lower faces vanish by the relative conditions. Naturality of the boundary and excision therefore gives
$$d_1\mu_1(u,v)=\mu_1(d_1u,v)+(-1)^{p+q}\mu_1(u,d_1v).$$
This is exactly the tensor-complex chain-map identity using total cohomological degree. Consequently cocycles multiply to cocycles and changing a cocycle by a boundary changes its product with another cocycle by a boundary.
