# Proposition 3.11

**Label:** Proposition 3.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L302)

Interpret $K(x,w)=\int e^{iw\cdot\xi}p(x,\xi)d\xi$ as an oscillatory integral. Away from $w=0$, the operator $T_w=(w\cdot\partial_\xi)/(i|w|^2)$ satisfies $T_we^{iw\cdot\xi}=e^{iw\cdot\xi}$. On a compact set where $|w|\ge c>0$ all its coefficients and their $w$ derivatives are bounded.

A mixed derivative $\partial_x^\beta\partial_w^\gamma K$ has amplitude $(i\xi)^\gamma\partial_x^\beta p$ of order at most $m+|\gamma|$. Integrating by parts $N$ times with $T_w$ lowers this to $m+|\gamma|-N$. Choose $N>m+|\gamma|+n$ to obtain a uniformly integrable bound. With compact frequency regularization the same estimates apply to differentiated cutoffs because each cutoff derivative on the transition annulus contributes a corresponding inverse power of the frequency. Their contributions tend to zero in the limit.

Thus every required derivative has a locally uniformly convergent integral away from zero. Taking arbitrarily many derivatives proves that $K$ is smooth there. In particular the operator kernel $K(x,x-z)$ is smooth off the diagonal.
