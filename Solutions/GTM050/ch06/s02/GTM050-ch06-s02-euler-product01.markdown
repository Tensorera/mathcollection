# 6.2 — The proof that they are equal is a simple exercise in the use of absolute convergence and the fundamental theorem of arithmetic

**Label:** The proof that they are equal is a simple exercise in the use of absolute convergence and the fundamental theorem of arithmetic

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch06-s02-the-euler-product-formula.tex#L4-L18)

**Status:** Solved

For real $s>1$ the integral test gives $\sum_{n\ge1}n^{-s}<\infty$. For a finite set of primes $p\le Y$ expand each factor as its absolutely convergent geometric series. Multiplying gives

```math
\prod_{p\le Y}(1-p^{-s})^{-1}
=\sum_{\substack{n\ge1\\p\mid n\Rightarrow p\le Y}}n^{-s},
```

because unique factorization associates exactly one exponent tuple to every included integer, with the zero tuple representing $1$. All omitted positive integers exceed $Y$, so the difference from the full sum is bounded by $\sum_{n>Y}n^{-s}$, which tends to zero. Thus the partial products converge and have limit $\sum_{n\ge1}n^{-s}$. This justifies both the infinite product and its expansion.
