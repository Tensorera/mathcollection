# 16.5.3(2) (extension of (16.5.6) to L²)

**Label:** 16.5.3(2) (extension of (16.5.6) to L²)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L117)

Given $f\in L^2$, choose polynomials $f_j\to f$ in $L^2$. They also converge in $L^p$ since $p\leq2$. Plancherel gives $\|U_\phi(f_j-f)\|_2\leq\|\phi\|_\infty\|f_j-f\|_2\to0$. Pass to a subsequence converging almost everywhere after application of $U_\phi$.

For every $t>0$, strict inequality $|U_\phi f(x)|>t$ implies $|U_\phi f_j(x)|>t$ eventually at each convergence point. Fatou's lemma therefore yields

$$m\{|U_\phi f|>t\}\leq\liminf_jm\{|U_\phi f_j|>t\}\leq(A\|f\|_p/t)^p.$$

The approximants are absolutely continuous, so their weak estimates were established already. This proves the extension with the same constant.
