# Proposition 3.10 — amplitude reduction and equation (3.11)

**Label:** Proposition 3.10 — amplitude reduction and equation (3.11)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L238) · [Equation (3.11)](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L255)

Take the Fourier transform in the last variable, $\hat q(x,\xi,\zeta)=(2\pi)^{-n}\int e^{-iz\cdot\zeta}q(x,\xi,z)dz$. With $w(\xi)=(1+|\xi|^2)^{1/2}$, compact support and repeated integration by parts in $z$ give $|\partial_x^\beta\partial_\xi^\alpha\hat q(x,\xi,\zeta)|\le C_{N\alpha\beta}w(\xi)^{m-|\alpha|}w(\zeta)^{-N}$ for every $N$.

Insert Fourier inversion for $u(z)$ into (3.10), initially with a frequency cutoff. The $z$ integral produces $\hat q(x,\xi,\xi-\eta)$. Putting $\zeta=\xi-\eta$ yields the symbol $p(x,\eta)=\int e^{ix\cdot\zeta}\hat q(x,\eta+\zeta,\zeta)d\zeta$ and $Qu=L(p)u$. The estimate just obtained and rapid decay of $\hat u$ justify removal of the cutoff and interchange of the remaining integrals.

Each $\eta$ derivative lowers the order by one. An $x$ derivative can add one power of $\zeta$ through the exponential. For real $r$, $w(\eta+\zeta)^r\le C_rw(\eta)^rw(\zeta)^{|r|}$, so arbitrary decay in $\zeta$ absorbs all such powers. Thus $|\partial_x^\beta\partial_\eta^\alpha p|\le C_{\alpha\beta}w(\eta)^{m-|\alpha|}$. Its $x$ support lies in the compact projection of the amplitude support. The diagonal remainder calculation below gives the stronger $S_0^m$ assertion.
