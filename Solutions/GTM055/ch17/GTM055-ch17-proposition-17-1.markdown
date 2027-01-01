# Chapter 17 · Proposition 17.1.

**Label:** Proposition 17.1.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L233-L241)

**Status:** Solved

For $p>0$, $|af+bg|^p\le2^p(|a|^p|f|^p+|b|^p|g|^p)$, which proves closure under linear combinations. Absolute homogeneity and nonnegativity follow from the integral. At $p=1$ integrate the ordinary triangle inequality. For $p>1$ put $h=f+g$ and $q=p/(p-1)$. Hölder gives

$$\|h\|_p^p\le\int(|f|+|g|)|h|^{p-1}\,d\mu\le(\|f\|_p+\|g\|_p)\|h\|_p^{p-1}.$$

Divide when the left norm is positive. The zero case is immediate. For $0<p<1$, choose disjoint measurable $A,B$ of finite positive measure, as in the stated nontriviality condition. Their normalized indicators $u=\mu(A)^{-1/p}\chi_A$ and $v=\mu(B)^{-1/p}\chi_B$ have norm one, but $\|u+v\|_p=2^{1/p}>2$. Thus the triangle inequality fails.
