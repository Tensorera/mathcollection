# §7.3 — Renewal theorem and entropy of the one-sided β-shift

**Label:** §7.3 — Renewal theorem and entropy of the one-sided β-shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L94-L100)

Set $u_n=\beta^{-n}\theta_n$, $p_j=a_j\beta^{-j}$ for $j\ge1$ and $z_n=\beta^{-n}$. Multiplying the word recurrence by $\beta^{-n}$ gives $u_n=z_n+\sum_{j=1}^np_ju_{n-j}$. In the first summand of this convolution the factor after $a_1\beta^{-1}$ is $\beta^{-(n-1)}\theta_{n-1}$, correcting the exponent in line 97.

The digit expansion gives $\sum_{j\ge1}p_j=1$. The distribution is aperiodic because $p_1>0$, and its mean $m=\sum_{j\ge1}ja_j\beta^{-j}$ is finite and positive, since the digits are bounded and $\beta>1$. The forcing sequence $z_n$ is nonnegative and summable. The discrete renewal theorem, Theorem 0.18, therefore gives $u_n\to(\sum_{n\ge0}\beta^{-n})/m=\beta/((\beta-1)m)>0$.

Thus $n^{-1}\log\theta_n=\log\beta+n^{-1}\log u_n\to\log\beta$. The one-sided version of Theorem 7.13 gives $h(T|_{X_\beta})=\log\beta$.
