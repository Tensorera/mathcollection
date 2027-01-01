# Theorem 7.23.

**Label:** Theorem 7.23.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch07-s03-word-problem-for-groups.tex#L39) · [Theorem 7.22](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch07-s03-word-problem-for-groups.tex#L33)

**Status:** Solved

The positive primes form a recursive, hence recursively enumerable, subset of $\omega$, since trial division through the candidate is a bounded test. Theorem 7.22 supplies an integral polynomial $P(x,\mathbf y)$ such that $x$ is prime exactly when $P(x,\mathbf y)=0$ for some natural-number tuple $\mathbf y$.

Set $Q(x,\mathbf y)=x(1-P(x,\mathbf y)^2)$. This is an integral polynomial. If $P$ vanishes, the value is $x$, and the vanishing condition makes $x$ prime. If $P$ does not vanish, its integer square is at least one, so $Q\le0$ for natural-number arguments. Conversely every positive prime has a witness for the vanishing of $P$, at which $Q$ takes that prime value. Hence the positive values of $Q$ are precisely the positive primes.
