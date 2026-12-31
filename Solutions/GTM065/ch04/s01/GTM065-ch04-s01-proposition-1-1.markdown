# Proposition 1.1 (Sobolev)

**Label:** Proposition 1.1 (Sobolev)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L86)

The stated bound implies $s>n/2+k$. For each localized component $u$ and multi-index $|\alpha|\le k$, Cauchy–Schwarz gives $\int|\xi^\alpha\hat u(\xi)|d\xi\le\|u\|_s(\int|\xi|^{2|\alpha|}(1+|\xi|^2)^{-s}d\xi)^{1/2}$. The second integral is finite because its radial exponent at infinity is $n-1+2|\alpha|-2s<-1$. Fourier inversion and dominated differentiation therefore give $\|u\|_{C^k}\le C\|u\|_s$ for smooth localized functions.

Apply the estimate to every component in a finite trivializing system. Reconstruction multiplies by fixed smooth cutoffs and changes coordinates on compact supports, operations bounded in $C^k$. Hence $\|v\|_{C^k(X,E)}\le C'\|v\|_{W^s(X,E)}$ for smooth sections. A Sobolev-Cauchy sequence thus has a $C^k$ limit. Its distributional limit is the same as its Sobolev limit, which proves injectivity and gives the asserted inclusion. The exponent in the source is sufficient but stronger than the bound actually used.
