# Arithmetic in the cubic extension

**Label:** Arithmetic in the cubic extension

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s01-field-extensions.tex#L156-L180)

The rational-root test excludes both possible rational roots $1,-1$ of $p(x)=x^3-3x-1$. Since it is cubic, $p$ is irreducible. Its values at $1$ and $2$ have opposite signs, so a real root exists. For any such root $u$, $u^3=3u+1$ and $u^4=3u^2+u$. Therefore $u^4+2u^3+3=3u^2+7u+5$.

For the inverse, direct polynomial multiplication gives

$$(29-21x)(x^3-3x-1)+(7x^2-26x+28)(3x^2+7x+5)=111.$$

Evaluating at $u$ and dividing by $111$ gives $(3u^2+7u+5)^{-1}=(7u^2-26u+28)/111$. This verifies both the Bézout coefficients and the stated basis expansion.
