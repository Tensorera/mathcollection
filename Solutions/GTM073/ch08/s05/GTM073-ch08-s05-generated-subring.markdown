# Subring generated over R

**Label:** Subring generated over R

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch08-s01-ss05-ring-extensions.tex#L19)

Polynomial expressions in finitely many members of $X$, with coefficients in $R$, form a subring because any two expressions can be viewed as polynomials in their combined finite set of arguments. This ring contains $R$ and $X$ and is contained in every subring containing both, proving the description of $R[X]$ (with constants allowed when $X$ is empty).

Grouping a polynomial in $s_1,\ldots,s_i$ by powers of $s_i$ gives coefficients in $R[s_1,\ldots,s_{i-1}]$. Conversely expanding those coefficients gives a polynomial in all $i$ arguments. Hence $R[s_1,\ldots,s_{i-1}][s_i]=R[s_1,\ldots,s_i]$. The evaluation homomorphism from the polynomial ring onto this ring may have a nonzero kernel, as $X-1$ illustrates when the argument is $1$. Multiplication by elements of $R$ gives the indicated module structure, and restricting any module action along the inclusion of $R$ preserves the module axioms.
