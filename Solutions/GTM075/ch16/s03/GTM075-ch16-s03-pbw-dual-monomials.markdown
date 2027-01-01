# XVI.3, dual PBW monomials and absence of zero divisors

**Label:** XVI.3, dual PBW monomials and absence of zero divisors

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch16-the-universal-enveloping-algebra.tex#L309-L311)

**Status:** Solved

For a finitely supported multi-index $a$, write $x^a$ for the ordered PBW monomial and $a!=\prod_i a_i!$. Each generator is primitive. Expanding the coproduct in the original order therefore gives $\Delta(x^a)=\sum_{b+c=a}\binom{a}{b}x^b\otimes x^c$. No reordering is needed in a tensor factor. In the iterated coproduct a nonzero contribution to $f^b(x^a)$ requires exactly the prescribed letter in each slot. Thus $a=b$, and permuting the identical letters among their prescribed slots gives $a!$ contributions. Hence $f^b(x^a)=a!\,\mathbf1_{a=b}$.

In characteristic zero the map $\phi\mapsto\sum_a\phi(x^a)z^a/a!$ converts convolution into multiplication of coefficient families, by the displayed coproduct. For nonzero $\phi,\psi$ choose one nonzero coefficient of each and take the finite union of their supports. Restricting to monomials using these finitely many variables is an algebra map and sends both series to nonzero ordinary formal power series. Their product is nonzero since the lowest homogeneous parts multiply nontrivially in a polynomial domain. Therefore the full dual and its subalgebra $\mathcal U(L)'$ are domains.

The finite-linear-combination claim at line 311 needs qualification when the ordered basis is infinite. A functional may take value one on every basis vector, which is not a finite linear combination of the $f_i$ on degree one. Coefficient families or the finite-variable restriction argument above avoid that defect.
