# 18 THE PRIME NUMBER THEOREM

**Label:** §18 — Partial summation from ψ(x) to π(x)

**Status:** Solved

[Source, lines 71–111](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch17-s18-the-prime-number-theorem.tex#L71-L111)

Define $\pi_1(x)=\sum_{2\le n\le x}\Lambda(n)/\log n$. The lower limit avoids the undefined quotient at 1. Summation by parts yields

$$\pi_1(x)=\frac{\psi(x)}{\log x}+\int_2^x\frac{\psi(t)}{t\log^2t}\,dt.$$

Insert $\psi(t)=t+O(te^{-c_2\sqrt{\log t}})$. Integrating the main term by parts gives $\int_2^xdt/\log t+2/\log2$. For the error integral, the part through $x^{1/4}$ is $O(x^{1/4})$ and the rest is $O(xe^{-(c_2/2)\sqrt{\log x}})$ since $\log t\ge(\log x)/4$. The endpoint error obeys the latter bound too. Finally

$$0\le\pi_1(x)-\pi(x)=\sum_{2\le m\le\log_2x}\frac{\pi(x^{1/m})}{m}\le\sqrt x\log_2x.$$

This is absorbed by the error, giving $\pi(x)=\operatorname{li}x+O(xe^{-(c_2/2)\sqrt{\log x}})$ with any fixed convention for the additive constant of the logarithmic integral.
