# Theorem 4.13 — upper semicontinuity of kernel dimension

**Label:** Theorem 4.13 — upper semicontinuity of kernel dimension

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L222) · [Coefficient hypothesis](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L219)

Fix $t_0$ and use the bounded operators $A_t=L_t:W^m(E)\to L^2(E)$. In a finite trivializing atlas, fixed input and output cutoffs reduce the difference to sums of coefficient differences times derivatives of order at most $m$. Joint continuity on the compact localized supports gives uniform convergence of these coefficients as $t\to t_0$. Thus $\|A_t-A_{t_0}\|_{W^m\to L^2}\to0$.

Let $K=\ker A_{t_0}$ and take its orthogonal complement $M$ in the Hilbert space $W^m$. The restriction to $M$ is a bounded bijection onto the closed range of $A_{t_0}$, so the inverse theorem yields $\|u\|_{W^m}\le C\|A_{t_0}u\|_0$ for $u\in M$. Choose the parameter neighborhood so that $\|A_t-A_{t_0}\|<1/(2C)$. The triangle inequality and absorption give $\|u\|_{W^m}\le2C\|A_tu\|_0$ there. Hence $\ker A_t\cap M=0$.

Projection onto $K$ is now injective on $\ker A_t$, proving $\dim\ker A_t\le\dim K$. Theorem 4.8 identifies these kernels with the smooth kernels. This proves the theorem under the stated coefficient hypothesis. The choice $W^m\to L^2$ avoids the stronger coefficient control needed for the printed $L^2\to W^{-m}$ continuity argument.
