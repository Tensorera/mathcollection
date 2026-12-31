# Chapter 19 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L240-L254)

**Status:** Solved

For finite $D,F\subset\mathbb Z$, applying $\alpha_j$ to $E_Fx$ gives $\chi_F(j)\alpha_j(x)$. Hence $E_DE_F=E_FE_D=E_{D\cap F}$. In particular the symmetric operators multiply to $E_{\min(M,N)}$, and rectangles multiply by taking the minimum in each cutoff.

Suppose first that $X$ is a basis of the closed span $M$ in the indicated sense. Applying the continuous $\alpha_j$ to its expansions shows that the coefficients must equal $\alpha_j(x)$. Symmetric convergence gives pointwise bounded symmetric sums. Primary convergence gives two bounded sequences of one-sided partial sums and therefore pointwise bounded rectangular sums. Uniform boundedness on the Banach space $M$ gives the required common bound in each case.

Conversely suppose the corresponding bound is $C$. For any finite linear combination $y$ of the $x_n$, all sufficiently large symmetric intervals, or all rectangles with both cutoffs sufficiently large, contain its support. Then $E_Dy=y$ and $\|E_Dx-x\|\le(C+1)\|x-y\|$ for $x\in M$. Density proves convergence to $x$. For rectangles, taking differences with the left cutoff fixed sufficiently large proves the positive-side Cauchy criterion, and fixing the right cutoff proves the negative-side criterion. Both sides converge by completeness. Finally every competing expansion has the same coefficients by continuity and biorthogonality. This proves both equivalences.
