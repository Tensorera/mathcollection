# Theorem 4.13 — uniform estimate (4.4)

**Label:** Theorem 4.13 — uniform estimate (4.4)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L268) · [Operator-norm claim](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L285)

Under the additional assumption $\|L_t-L_0\|_{B_1\to B_2}\to0$, Lemma 4.14 gives $\|u\|_1\le C\|L_tu\|_2+C\epsilon\|u\|_1$ on $\mathcal H_0^\perp$. Taking $C\epsilon<1$ gives (4.4) with $\widetilde C=C/(1-C\epsilon)$. The reference to Lemma 4.13 at line 285 should be Lemma 4.14.

Joint continuity of the coefficients alone does not imply the operator-norm assertion for $B_1=L^2$, $B_2=H^{-m}$. On the circle let $D=-i\partial_x$ and $L_0=D$. For $t_j=1/j$ prescribe $L_{t_j}=(1+j^{-1/2}e^{-ijx})D$ for $j\ge4$. Interpolate the coefficient perturbations linearly between consecutive $t_j$ and set the perturbation zero at and below zero. Its sup norm tends to zero, so the family has jointly continuous coefficients, each smooth in $x$, and the perturbation has magnitude at most $1/2$, preserving ellipticity. On the unit $L^2$ mode $e^{ijx}$ with normalized circle measure the difference gives the constant $j^{1/2}$. Its $H^{-1}$ norm tends to infinity.

In fact (4.4) itself can fail for this family. At $t_j$ take $u_j=e^{ijx}/j$. Then $L_{t_j}u_j=e^{ijx}+j^{-1/2}$, which alone does not contradict the estimate. Instead choose a zero-mean $u_j$ by solving $Du_j=(1+j^{-1/2}e^{-ijx})^{-1}e^{i(j+1)x}$. The right side has zero mean for $j>1$ by its convergent geometric expansion. Its frequency-one coefficient is $-j^{-1/2}$, so $\|u_j\|_0\ge j^{-1/2}$ while $\|L_{t_j}u_j\|_{-1}=(1+(j+1)^2)^{-1/2}$. Their ratio diverges. The theorem remains valid by using $W^m\to L^2$ as in its separate solution, but the printed uniform estimate is false under the literal hypotheses.
