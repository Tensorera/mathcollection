# Remarks after Lemma 4.6 (2)

**Label:** Remarks after Lemma 4.6 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L6)

Let $f\in L^1$ and put $M_n=E(f\mid\mathcal F_n)$. The family is uniformly integrable. Indeed $E|M_n|\le E|f|$ and for $A_n=\{|M_n|>K\}$ we have $m(A_n)\le\|f\|_1/K$ and $\int_{A_n}|M_n|\,dm\le\int_{A_n}|f|\,dm$. Absolute continuity of the integral makes the latter uniformly small as $K\to\infty$.

If the sigma-algebras increase, the tower property makes $(M_n)$ a uniformly integrable martingale. Doob's convergence theorem gives an almost-everywhere and $L^1$ limit $M$. It is measurable for $\mathcal F=\sigma(\bigcup_n\mathcal F_n)$. For $A\in\mathcal F_N$ and $n\ge N$, $\int_AM_n\,dm=\int_Af\,dm$. Passage to the limit and the monotone class theorem extend this equality from the union algebra to $\mathcal F$. Hence $M=E(f\mid\mathcal F)$.

If the sigma-algebras decrease, $E(M_n\mid\mathcal F_{n+1})=M_{n+1}$. The reverse martingale convergence theorem gives almost-everywhere convergence, and the established uniform integrability gives $L^1$ convergence. A pointwise limit version is measurable for every $\mathcal F_n$ by considering tails. Integrating over any member of their intersection identifies the limit as $E(f\mid\bigcap_n\mathcal F_n)$. The arguments apply separately to real and imaginary parts.
