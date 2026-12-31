# §7.3 — Admissible β-blocks and the recurrence for θ_n

**Label:** §7.3 — Admissible β-blocks and the recurrence for θ_n

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L94)

A word $b_1\ldots b_n$ occurring in $X_\beta$ necessarily satisfies $b_j\ldots b_n\le a_1\ldots a_{n-j+1}$ for every $j$, by applying the defining inequality to its successive shifts. Conversely these finite inequalities allow us to append infinitely many zeros. A strictly smaller suffix remains smaller, and an equal suffix followed by zeros cannot exceed the remaining nonnegative digits of $a$. Later shifts are all zero. Thus the condition is sufficient.

One admissible word is the prefix $a_1\ldots a_n$, since $T^ja\le a$. Every other admissible word has a unique first disagreement $j$ with this prefix, where $b_j<a_j$. There are $a_j$ choices for that digit, and the remaining suffix can be any admissible word of length $n-j$. To verify the latter freedom, consider a suffix starting before or at $j$. Compared with the corresponding suffix of $a$, it is strictly smaller at the position of the reduced digit. That suffix of $a$ is itself at most the initial sequence $a$ by self-admissibility, so the required comparison holds. Suffixes starting after $j$ satisfy the condition by the chosen tail.

Consequently $\theta_0=1$ and $\theta_n=1+\sum_{j=1}^na_j\theta_{n-j}$. The optional term $a_0\theta_n$ vanishes when $a_0=0$. This first-disagreement argument corrects the inconsistent digit indices in the expanded case list of line 94.
