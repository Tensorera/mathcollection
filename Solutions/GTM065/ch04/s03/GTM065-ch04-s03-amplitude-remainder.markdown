# Proposition 3.10 — remainder (3.13) and principal symbol

**Label:** Proposition 3.10 — remainder (3.13) and principal symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L257) · [Remainder claim](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L287)

Use (3.11) and expand the second argument of $\hat q$ by the fundamental theorem of calculus. Fourier inversion in the last argument gives $p(x,\eta)=q(x,\eta,x)+E(x,\eta)$ with

$E=\sum_j\int_0^1\int e^{ix\cdot\zeta}\zeta_j\partial_{\xi_j}\hat q(x,\eta+t\zeta,\zeta)d\zeta\,dt$.

After $\alpha$ derivatives in $\eta$ and $\beta$ in $x$, integration by parts in the compactly supported last variable of $q$ bounds the integrand by $C_Nw(\zeta)^{1+|\beta|-N}w(\eta+t\zeta)^{m-1-|\alpha|}$. The inequality $w(\eta+t\zeta)^r\le C_rw(\eta)^rw(\zeta)^{|r|}$ holds uniformly for $0\le t\le1$. Choose $N>n+1+|\beta|+|m-1-|\alpha||$. Integration yields the full derivative bound $Cw(\eta)^{m-1-|\alpha|}$, proving $E\in\tilde S_0^{m-1}$, including (3.13).

Consequently $\lambda^{-m}E(x,\lambda\eta)\to0$ for $\eta\ne0$. The principal symbol is the prescribed limit of $q(x,\lambda\eta,x)/\lambda^m$. Finally $p-\psi\sigma_m(p)=(q(x,\eta,x)-\psi\sigma_m(q)(x,\eta,x))+E$ has order $m-1$ by hypothesis (b) and the derivative estimates. This proves $p\in S_0^m$. A bound on $E$ alone without derivative estimates would not establish this last assertion.
