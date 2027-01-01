# The Kronecker–Weber Theorem

**Label:** Chapter 14, squares of principal units at 2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch14-the-kronecker-weber-theorem.tex#L582)

## Solution

Here $U_1=1+4\mathbb Z_2$. For $a\in\mathbb Z_2$ one has $(1+4a)^2=1+8(a+2a^2)$, so $U_1^2\subseteq1+8\mathbb Z_2$. Conversely, for any $b\in\mathbb Z_2$ the polynomial $2X^2+X-b$ has a solution modulo two, and its derivative $4X+1$ is odd. Hensel's lemma gives $a\in\mathbb Z_2$ satisfying $a+2a^2=b$. Then $(1+4a)^2=1+8b$, proving equality.

The map $1+4a\mapsto a\bmod2$ is a surjective homomorphism with kernel $1+8\mathbb Z_2$, so $U_1/U_1^2\simeq\mathbb Z/2\mathbb Z$. Together with the valuation and sign factors this gives a three-dimensional square-class group over $\mathbb F_2$. Kummer theory consequently excludes four independent quadratic extensions of $\mathbb Q_2$.
