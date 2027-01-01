# Chapter 2 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L29-L35)

**Status:** Solved

Line 29 prints $\sum_i\lambda_1x_i=0$ in the premise but $\lambda_i$ in the conclusion. Literally this is not necessary for an extension. Take the identity on $\mathbb C$, $M=\{1,2\}$, and coefficients $0,1$. The printed premise holds and the conclusion fails. The hint and the phrase about all dependencies indicate the intended premise $\sum_i\lambda_i x_i=0$.

For this corrected condition necessity follows by applying a linear extension to the relation. Conversely on $L=\operatorname{span}M$ define

```math
S\left(\sum_i\alpha_i x_i\right)=\sum_i\alpha_i\varphi(x_i).
```

Subtracting two representations produces a zero relation, so their proposed images agree. Concatenating sums and multiplying coefficients proves linearity. Single-term sums give the prescribed values. Every linear extension must agree with this formula on $L$, and [Problem D](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L24) extends $S$ to $\mathcal E$.

On a basis all dependencies are trivial after collecting repeated vectors. Any assignment therefore extends uniquely to the entire space. A bijection between bases of equal cardinality extends to an isomorphism, since the inverse assignment extends to its inverse by uniqueness. Conversely an isomorphism carries an independent spanning set to an independent spanning set, so the dimensions agree.
