# Remark after Corollary 4.14.4 — Shannon–McMillan–Breiman theorem

**Label:** Remark after Corollary 4.14.4 — Shannon–McMillan–Breiman theorem

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s05-properties-of-h-t-a-and-h-t.tex#L194-L198)

Let $\xi=\{A_1,\ldots,A_r\}$ and $\mathcal F_j=\bigvee_{i=1}^jT^{-i}\mathcal A(\xi)$, with $\mathcal F_0$ trivial. Write $q_{a,j}=E(\chi_{A_a}\mid\mathcal F_j)$ and $I_j=-\sum_a\chi_{A_a}\log q_{a,j}$, assigning arbitrary finite values on the null events where the observed conditional probability vanishes. Martingale convergence gives $I_j\to I_\infty$ almost everywhere, with $I_\infty$ defined by the infinite future. Indeed the conditional probabilities converge, and on $A_a$ the limiting probability is positive almost everywhere by the conditional-expectation identity.

There is an integrable envelope. For each $a$ and $t>0$, let $D_j$ be the event that $j$ is the first index at which $q_{a,j}<e^{-t}$. These events are disjoint and $D_j\in\mathcal F_j$. Thus $\sum_jm(A_a\cap D_j)=\sum_j\int_{D_j}q_{a,j}\,dm\le e^{-t}$. Summing over $a$ gives $m(\sup_j I_j>t)\le re^{-t}$. Consequently $I^*=\sup_j I_j$ is integrable and $I_j\to I_\infty$ in $L^1$. The conditional-entropy formula gives $\int I_\infty\,dm=H(\xi\mid\bigvee_{i\ge1}T^{-i}\xi)=h(T,\xi)$.

The finite-word probability chain rule, starting with the final symbol, gives almost everywhere

```math
-\log m(B_n(x))=\sum_{i=0}^{n-1}I_{n-1-i}(T^ix).
```

This follows by successively dividing each suffix probability by that of its shorter suffix, using preservation to identify suffix probabilities with the corresponding initial block probabilities. Let $R_K=\sup_{j\ge K}|I_j-I_\infty|$. These functions decrease to zero almost everywhere and are bounded by $2I^*$, so $\int R_K\,dm\to0$. Except for the final $K$ summands, the normalized difference from the ordinary average of $I_\infty$ is bounded by $n^{-1}\sum_{i=0}^{n-1}R_K(T^ix)$. By the ergodic theorem its limit is $\int R_K\,dm$ almost everywhere. Each of the final $K$ error terms divided by $n$ tends to zero almost everywhere, since for integrable $I^*$ the sum $\sum_n m(I^*>\varepsilon n)$ is finite, and preservation and Borel–Cantelli apply along the iterates. Letting $K\to\infty$ and using ergodicity for $I_\infty$ gives the asserted almost-everywhere limit. The normalized error also tends to zero in $L^1$ by averaging $\|I_j-I_\infty\|_1$. The ordinary averages converge in $L^1$ by truncation and the mean ergodic theorem for bounded functions.

Writing $h=h(T,\xi)$, the result implies $m(B_n(x))^{1/n}\to e^{-h}$ almost everywhere, in particular exponential decay when $h>0$.

For the covering assertion fix $0<\varepsilon<1$, $\delta>0$ and $0<\eta<\min(\varepsilon,1-\varepsilon)$. For sufficiently large $n$ the union of block cells whose probabilities lie between $e^{-n(h+\delta)}$ and $e^{-n(h-\delta)}$ has mass at least $1-\eta$. There are at most $e^{n(h+\delta)}$ such cells, giving an upper bound on $g_n(\varepsilon)$. Any collection covering mass $1-\varepsilon$ must cover at least $1-\varepsilon-\eta$ inside this union. Each cell there has mass at most $e^{-n(h-\delta)}$, so

```math
(1-\varepsilon-\eta)e^{n(h-\delta)}\le g_n(\varepsilon)\le e^{n(h+\delta)}.
```

Taking normalized logarithms and letting $\delta\downarrow0$ proves the claimed limit, including $h=0$.

Finally the integral of $-n^{-1}\log m(B_n(x))$ equals $n^{-1}H(\bigvee_{i=0}^{n-1}T^{-i}\xi)$ by summing over cells. The $L^1$ convergence gives Corollary 4.9.1 in the ergodic case. For general measure-preserving transformations the same proof uses the conditional ergodic limit $E(I_\infty\mid\mathcal I)$ instead of its constant mean. The error bound uses $E(R_K\mid\mathcal I)\downarrow0$ almost everywhere by monotone convergence applied to the integrable dominating function. Integration then gives the general corollary. The ergodic-only statement printed on line 194 by itself would not justify the nonergodic case.
