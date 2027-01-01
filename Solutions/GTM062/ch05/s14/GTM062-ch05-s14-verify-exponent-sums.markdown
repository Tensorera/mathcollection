# Exponent sums and the derived subgroup of a free group.

**Label:** Exponent sums and the derived subgroup of a free group.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss04-the-lower-central-series-and-the-derived-series.tex#L77)

**Status:** Solved

Let $F=F(X)$ and $A=\bigoplus_{x\in X}\mathbf Z e_x$. For a written word $w$, each exponent sum $\log_xw$ is an integer and only finitely many are nonzero. Inserting or deleting an inverse pair changes the relevant sum by $1-1=0$. Hence $\lambda(w)=\sum_x(\log_xw)e_x$ is well-defined on $F$.

Concatenation adds exponent sums, making $\lambda$ a homomorphism. It is onto because $\lambda(x)=e_x$. Its abelian target gives $F'\le\ker\lambda$. Conversely, in $F/F'$ the letters commute, so any word has image equal to the product of the powers of the images of its distinct letters, with exponents given by the corresponding sums. If every sum is zero, this product is the identity. Thus $\ker\lambda=F'$ and $F/F'\cong A$.

For infinite $X$ the finite-support direct sum is essential, since words involve only finitely many letters.
