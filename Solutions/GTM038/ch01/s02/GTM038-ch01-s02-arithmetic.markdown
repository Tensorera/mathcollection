# Sums, products, and quotients

**Label:** Sums, products, and quotients

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch01-s02-complex-differentiable-functions.tex#L38)

**Status:** Solved

Fix $a$ and use Definition 2.1 to write $f(z)-f(a)=\sum_j(z_j-a_j)F_j(z)$ and similarly for $g$ with coefficients $G_j$. The coefficients are continuous at $a$, so both functions are continuous there.

For the sum use coefficients $F_j+G_j$. For the product use $g(z)F_j(z)+f(a)G_j(z)$, obtained by inserting $f(a)g(z)$ in the difference. If $g(a)\ne0$, continuity makes $g$ nonzero on a neighborhood of $a$. On that neighborhood the reciprocal has coefficients $-G_j(z)/(g(z)g(a))$. These are continuous at $a$. Applying the product result to $f$ and $1/g$ proves the quotient assertion wherever its denominator is nonzero.
