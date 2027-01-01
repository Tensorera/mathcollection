# Proposition 20.10. — The intermediate value theorem

**Label:** Proposition 20.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch20-chapter-20-nonstandard-mathematics.tex#L228)

**Status:** Solved

Let $H$ be a positive infinite hypernatural and put $x_i=a+i(b-a)/H$ for $0\le i\le H$. For every ordinary positive integer $n$, the finite grid of $n+1$ points has a first index where the function is nonnegative, since the left endpoint has negative value and the right endpoint positive value. The assertion that such a least index exists is first-order in the grid formula and $f$. Transfer gives a $j$ with $1\le j\le H$, ${}^*f(x_{j-1})<0$ and ${}^*f(x_j)\ge0$.

The grid spacing $(b-a)/H$ is infinitesimal, so the two points have the same standard part $c\in[a,b]$. By relative continuity and 20.9 their function values are both infinitely close to $f(c)$. The first inequality forces $f(c)\le0$ and the second forces $f(c)\ge0$. Therefore $f(c)=0$.
