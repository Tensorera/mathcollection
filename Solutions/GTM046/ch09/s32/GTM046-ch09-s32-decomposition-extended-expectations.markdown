# Decomposition of submartingales.

**Label:** Decomposition of submartingales.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch09-s32-centerings-martingales-and-a-s-convergence.tex#L180-L222)

**Status:** Solved

Existence of extended expectations alone does not justify the decomposition. Even for finite-valued variables take $X_1=0$ and $X_n=Z$ for $n\ge2$, where $Z$ is a positive integer with $P(Z=k)=1/[k(k+1)]$. This is an extended submartingale. Its first predictable increment is $EZ=+\infty$, so subtracting the compensator produces $X'_2=-\infty$ and the martingale identity fails. No decomposition with a finite first predictable increment and an integrable martingale is possible since $\mathcal F_1$ is trivial.

For finite-valued adapted variables with defined conditional means, the forward construction works algebraically when every $m_k=E(X_k\mid\mathcal F_{k-1})$ is finite almost surely. Set $A_1=0$, $A_n=\sum_{k=2}^n(m_k-X_{k-1})$ and $M_n=X_n-A_n$. For a submartingale $A_n$ increases. If each $M_n$ has a defined expectation, conditional translation gives $E(M_n\mid\mathcal F_{n-1})=M_{n-1}$, first on sets where the translations are bounded and then by exhaustion. For the ordinary martingale conclusion require $M_n\in L^1$. Even with finite conditional means this need not follow. Take $X_1=Z$, $X_2=2ZB$ with an independent fair bit $B$. To see the danger for centered residuals take instead $X_1=-1/Z$, $X_2=2ZB$. Then $A_2=Z+1/Z$ and $M_2=(2B-1)Z-1/Z$ has both parts of infinite expectation.

For the reverse construction with integrable $X_1$, monotonicity gives $EX_n\le EX_1$. If $\inf EX_n> -\infty$, every $X_n$ is integrable, and monotone convergence gives $EA_1=EX_1-\lim EX_n<\infty$ for the displayed tail compensator. Its tails tend to zero almost surely and in $L^1$, and conditioning the difference of successive tails gives the reverse martingale identity. Without the lower bound even $X_n=-n$ has every reverse increment equal to one and infinite tail compensator. If the terminal expectation is itself infinite, the reverse sequence $X_1=Z$, $X_n=0$ for $n\ge2$ already has an infinite conditional increment. Thus infinite expectations require separate finiteness checks throughout. The claimed bounded-$L^1$ conclusions retain their original hypotheses.
