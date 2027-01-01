# Chapter III §10 — Theorem 8. Details of the inductive argument

**Label:** Theorem 8, details left to the reader

[Source, lines 86–94](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch03-ex06-exercises.tex#L86-L94)

**Status:** Solved

Let $\phi:A_1\to A_2$ be the given surjective homomorphism. The single-variable extension sends $\sum a_jx_{11}^j$ to $\sum\phi(a_j)x_{12}^j$. Coefficientwise addition and convolution show this is a homomorphism, surjectivity follows by lifting coefficients, and uniqueness follows because coefficients and the variable determine every polynomial. If $\phi$ is injective, uniqueness of polynomial coefficients gives injectivity of the extension.

Assume the result through $r-1$ variables and let $B_i=A_i[x_{1i},\ldots,x_{r-1,i}]$. By induction there is a unique extension $\psi:B_1\to B_2$ with the desired properties on the first $r-1$ variables. Algebraic independence means that $x_{ri}$ is transcendental over $B_i$, so the full ring is $B_i[x_{ri}]$. Apply the single-variable result to $\psi$, sending $x_{r1}$ to $x_{r2}$. This produces the desired map, which is surjective and is injective when $\phi$ is. Any competing extension restricts to $\psi$ on $B_1$ and then agrees on $x_{r1}$, proving uniqueness.

For the two accompanying consequences, in a polynomial ring over a domain the leading coefficient of a product of nonzero polynomials is the nonzero product of their leading coefficients. Hence adjoining a variable preserves the domain property and degrees add. If a product is $1$, both degrees must be zero, so its factors are units of the coefficient ring. Repeating this argument one variable at a time proves (1) and (2), including the converse that a coefficient-ring unit remains a unit.
