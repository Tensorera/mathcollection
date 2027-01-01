# EXAMPLE.

**Label:** EXAMPLE.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss04-the-galois-group-of-a-polynomial.tex#L145)

Let $f=T^4-10T^2+4$. A rational root would have square $5\pm\sqrt{21}$, impossible. If $f$ factors into monic quadratics over $\mathbf Q$, Gauss's lemma gives integral coefficients. Comparing cubic coefficients gives a factorization $(T^2+aT+b)(T^2-aT+d)$ with $a,b,d\in\mathbf Z$. The other coefficients require $bd=4$, $a(d-b)=0$ and $b+d-a^2=-10$.

If $a=0$, then $b,d$ would be roots of $Z^2+10Z+4$, whose discriminant $84$ is not a square. If $b=d$, then $b=\pm2$ and $a^2=10+2b$ is either $14$ or $6$, also impossible. Thus $f$ is irreducible. Its resolvent is $(T+10)(T-4)(T+4)$, so the resolvent splitting field is $\mathbf Q$. Proposition 4.11 gives the Klein four group $V$.
