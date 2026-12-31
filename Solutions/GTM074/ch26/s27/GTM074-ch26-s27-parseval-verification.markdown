# 27 THE LARGE SIEVE

**Label:** §27 — Parseval's identity and the centered derivative estimate

**Status:** Solved

[Source, lines 288–307](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch26-s27-the-large-sieve.tex#L288-L307)

For $S(\alpha)=\sum_{n=M+1}^{M+N}a_ne^{2\pi in\alpha}$, expand the finite product $S\bar S$. Since $\int_0^1e^{2\pi i(n-m)\alpha}\,d\alpha$ equals 1 for $n=m$ and zero otherwise, $\int_0^1|S|^2=\sum_n|a_n|^2$. Applying the same calculation to the derivative gives $\int_0^1|S'|^2=4\pi^2\sum_nn^2|a_n|^2$.

Before applying Gallagher's inequality, multiply $S$ by an integral-frequency exponential to shift the first index to $1-\lfloor(N+1)/2\rfloor$. This preserves every sampled modulus and the coefficient norm. The shifted indices satisfy $|n|\le N/2$, so Cauchy–Schwarz yields $\int_0^1|SS'|\le\pi N\sum_n|a_n|^2$ for the shifted polynomial. The disjoint sampling intervals thus give the constant $\delta^{-1}+\pi N$. The shift must precede estimation of the derivative, whose norm itself need not be shift invariant.
