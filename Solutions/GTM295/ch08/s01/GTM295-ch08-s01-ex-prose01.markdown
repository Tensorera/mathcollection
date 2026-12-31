# GTM295 · Lack of memory after (8.1)

- **Statement:** [Unnumbered exercise, line 78](../../../../ConvertedLatex%28EN%29/GTM295/chapters/ch08-s03-discrete-distributions.tex#L78)
- **Status:** Solved

Write $S(t)=P(X\ge t)$ on the nonnegative half-line. Then $S(0)=1$ and $S$ decreases weakly to zero since $X$ is finite. If $S(t)=0$ for some positive $t$, then $S(t/n)^n=0$ for all $n$, so $P(X>0)=0$. Otherwise $H=-\log S$ is finite, nondecreasing and additive by (8.1). Thus $H(q)=qH(1)$ for nonnegative rationals by repeated addition and division. Squeezing between rationals gives $H(t)=\lambda t$ for all $t\ge0$, with $\lambda=H(1)>0$ by the limit at infinity. Hence $S(t)=e^{-\lambda t}$, the exponential tail, also giving $P(X>t)$ by taking limits from above.
