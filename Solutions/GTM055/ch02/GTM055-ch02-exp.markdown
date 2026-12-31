# Chapter 2 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L155)

**Status:** Solved

Use induction on the dimension over the default field $\mathbb C$. The empty basis handles dimension zero. In positive dimension choose an eigenvector $x_1$ by [Problem O](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L150). The line $L=\mathbb Cx_1$ is invariant, so $T$ induces $\overline T(x+L)=Tx+L$ on $\mathcal E/L$. By induction choose an upper triangular basis $\overline x_2,\ldots,\overline x_n$ there and lift it to $x_2,\ldots,x_n$. These lifts together with $x_1$ span and are independent, as follows by projecting any spanning question or relation to the quotient and then handling $L$.

For $j\ge2$, triangularity in the quotient says $Tx_j\in L+\operatorname{span}\{x_2,\ldots,x_j\}$. Also $Tx_1\in L$. These are exactly the upper triangular column conditions. Finally $\det(zI-A)=\prod_{i=1}^n(z-\alpha_{ii})$ for an upper triangular matrix, so its diagonal lists precisely the eigenvalues, repeated according to algebraic multiplicity.
