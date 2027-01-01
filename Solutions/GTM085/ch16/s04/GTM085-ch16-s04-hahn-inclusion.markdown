# 16.4.9(3) (Hahn’s inclusion (16.4.23))

**Label:** 16.4.9(3) (Hahn’s inclusion (16.4.23))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L389)

For finitely supported $\phi,\psi$, define $Q=\sum_n(\phi*\psi)(n)\widehat f(n)\widehat g(n)$. The two endpoint bounds are $|Q|\leq\|\phi\|_1\|\psi\|_\infty\|f\|_2\|g\|_2$ and $|Q|\leq\|\phi\|_2\|\psi\|_2\|f\|_1\|g\|_\infty$. Multilinear interpolation with weight $t=2/p-1$ on the first endpoint gives exponents $(p,p',r_p,r_p')$, where $1/r_p=3/2-1/p$.

Duality in the $g$ variable yields $\|\phi*\psi\|_{r_p,r_p}\leq\|\phi\|_p\|\psi\|_{p'}$. Truncating both sequences gives convergence of each convolution coefficient by absolute convergence and Hölder, with the same uniform norm bound. Testing first on polynomials then extending by density proves the inequality for arbitrary sequences, since $1\leq r_p\leq2$. Multiplier duality gives the estimate at $r_p'$ and interpolation gives it throughout $[r_p,r_p']$. This proves (16.4.23).
