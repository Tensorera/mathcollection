# 5.7

**Label:** 5.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L59)

## Solution

Suppose $p$ is odd and put $K=\mathbb Q(\zeta_p)$. Let $u_1,\ldots,u_r$ be a basis of the free part of its units. By Leopoldt's theorem for abelian fields, the vectors of their local logarithms at the embeddings above $p$ are linearly independent over $\mathbb Q_p$. Hence the map $T:\mathbb Z_p^r\to\prod_\sigma K_{\mathfrak p}$ formed from these vectors is injective. By compactness its image on $\mathbb Z_p^r\setminus p\mathbb Z_p^r$ is bounded away from zero.

Suppose $\varepsilon\equiv a\pmod{p^N}$ with $a$ rational integral. Necessarily $p\nmid a$. Each $\log_p(\sigma\varepsilon)-\log_p a$ belongs to $p^N\mathcal O_{K_{\mathfrak p}}$ by the logarithm series. Summing over $\sigma$ gives $-(p-1)\log_p a$ in the same ideal since the norm is a sign. Thus all the logarithms of $\varepsilon$ lie in that ideal. For sufficiently large $N$ the compactness bound implies that all free exponents of $\varepsilon$ are divisible by $p$. Write $\varepsilon=\xi v^p$ with $\xi\in\mu_{2p}$ and $v$ a unit.

Put $\pi=\zeta_p-1$. Choose an integer $b$ representing $v$ modulo $\pi$. Binomial expansion gives $v^p\equiv b^p\pmod{\pi^2}$. Hence $\xi$ is congruent to a rational $p$-adic unit modulo $\pi^2$. But $\xi=\pm\zeta_p^k\equiv\pm(1+k\pi)\pmod{\pi^2}$, and a rational integer divisible by $\pi$ is divisible by $\pi^{p-1}$. Thus $p\mid k$. The remaining sign is a $p$th power, proving the claim.

## Source note

The assertion needs odd $p$. At $p=2$, the unit $-1$ in $\mathbb Q(\zeta_2)=\mathbb Q$ is rational and is not a square.
