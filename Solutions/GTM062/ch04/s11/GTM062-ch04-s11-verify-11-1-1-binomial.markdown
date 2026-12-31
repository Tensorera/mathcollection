# 11.1.1. Theorem (Sylow). The binomial coefficient

**Label:** 11.1.1. Theorem (Sylow). The binomial coefficient

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss01-sylow-s-theorem.tex#L11)

**Status:** Solved

Let $|G|=p^r l$ with $p\nmid l$ and $0\le\alpha\le r$. Factoring the first numerator term out of the binomial coefficient gives

```math
\binom{p^r l}{p^\alpha}=p^{r-\alpha}l\prod_{j=1}^{p^\alpha-1}\frac{p^r l-j}{j}.
```

For $1\le j<p^\alpha$, write $j=p^s u$ with $p\nmid u$. Then $s<\alpha\le r$, so $p^r l-j=p^s(p^{r-s}l-u)$ has exactly the same $p$-adic valuation $s$ as $j$. Every displayed ratio contributes valuation zero. The full binomial coefficient therefore has valuation $r-\alpha$, also when $\alpha=0$ and the product is empty.

Right multiplication permutes the elements of $G$ and hence the subsets of any fixed size. Their orbits partition the collection. If every orbit size were divisible by $p^{r-\alpha+1}$, their sum would be divisible by that power, contrary to the computation. Thus the orbit required at line 14 exists.
