# 16.5.3 (Kaczmarz’s stronger equivalence)

**Label:** 16.5.3 (Kaczmarz’s stronger equivalence)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L117)

For $1<p\leq\infty$, assume first that $\phi\in(p,1)$. Duality gives $\phi\in(\infty,p')$, hence $\Phi=U_\phi\beta\in L^{p'}$. Remove the constant-frequency projection. For each $f\in L^p$, $G(x)=\int_0^xU_\phi f(y)\,dy$ is periodic and absolutely continuous. The function $\Phi*f$ is continuous by Hölder and continuity of translations in one finite-exponent factor. Its derivative is $U_\phi f$ distributionally, so it differs from $G$ by a constant. The interval estimate of part (1) gives $B_{p'}(\Phi)\leq2\pi\|\phi\|_{p,1}$ for the normalized symbol, using the $L^1$ norm of $U_\phi f$ directly.

Conversely, $\Phi\in V_{p'}$ implies $\operatorname{Var}(\Phi*f)\leq4B_{p'}(\Phi)\|f\|_p$ by selecting subfamilies of increments. Thus $D(\Phi*f)$ is a measure of variation bounded by a constant times $\|f\|_p$. For finite $p$, approximate $f$ in $L^p$ by polynomials $t_j$. The derivative measures $D(\Phi*t_j)$ have polynomial densities and converge in variation to $D(\Phi*f)$. Absolute continuity is closed in variation, so the latter is an $L^1$ density. Its coefficients are $\phi(n)\widehat f(n)$ at nonzero frequencies. Restoring the constant-frequency term proves $\phi\in(p,1)$.

For $p=\infty$, boundedness of $\phi$ already gives $L^\infty\subset L^2\xrightarrow{U_\phi}L^2\subset L^1$. The preceding necessity argument therefore also yields $\Phi\in V_1$. This completes both directions including the endpoint.
