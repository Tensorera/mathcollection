# GTM027 · Chapter 6 · I

- **Statement:** [ch06-ex01-problems.tex, I](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch06-ex01-problems.tex)
- **Status:** Solved

Put $E_0=X^2$ and choose $E_n=\{e<r_n\}$ for $n\ge1$ with $r_n\downarrow0$ strictly and $E_{n+1}^3\subseteq E_n$. This is possible by applying (ii) twice for fourfold composition, decreasing radii further to at most half the preceding one and using diagonal padding.

Charge $2^{-n}$ for a directed step in $E_n$ and take $p$ to be the infimum of total charges of finite paths, allowing any valid level per step. Concatenation gives the triangle inequality and diagonal steps give zero self-distance.

A path costing less than $2^{-n}$ has endpoints in $E_n$. Induct on path length simultaneously for all $n$. The empty path is clear. Split at a step crossing half the actual total cost. Both outer paths cost less than $2^{-n-1}$ and the middle step itself has level at least $n+1$. Induction and triple composition prove the claim. Consequently

```math
\{p<2^{-n}\}\subseteq E_n\subseteq\{p\le2^{-n}\}.
```

This gives definiteness and both uniform comparisons by choosing $n$ with $r_n,2^{-n}<s$ and taking their minimum as $r$. Symmetric $e$ permits path reversal at unchanged cost, yielding a metric.
