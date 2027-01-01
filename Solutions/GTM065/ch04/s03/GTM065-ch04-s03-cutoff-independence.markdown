# Definition 3.8 — independence of the local principal symbol

**Label:** Definition 3.8 — independence of the local principal symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L191)

Suppose two local representatives act alike on tests supported in a common neighborhood of $x$. Choose $a\in C_c^\infty$ there with $a(x)=1$. For $\xi\ne0$ set $u_t(z)=a(z)e^{it z\cdot\xi}$. Fourier translation gives

$t^{-m}e^{-itx\cdot\xi}L(p)u_t(x)=\int e^{ix\cdot\eta}t^{-m}p(x,t\xi+\eta)\hat a(\eta)d\eta$.

For fixed $\eta$ the symbol factor tends to $\sigma_m(p)(x,\xi)$ by the locally uniform homogeneous limit. The symbol bounds and the two-sided weight inequality bound its absolute value for $t\ge1$ by $C_{x,\xi}(1+|\eta|)^{|m|}$. This times $|\hat a|$ is integrable. Dominated convergence and Fourier inversion give the limit $a(x)\sigma_m(p)(x,\xi)=\sigma_m(p)(x,\xi)$. The limit depends only on the operator on the common test neighborhood. Thus changing a cutoff or representative cannot change the principal symbol at $x$. Applying the argument to each matrix entry proves the bundle version.
