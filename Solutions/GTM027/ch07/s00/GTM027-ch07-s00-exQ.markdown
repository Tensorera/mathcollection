# GTM027 · Chapter 7 · Q

- **Statement:** [ch07-ex01-problems.tex, Q](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch07-ex01-problems.tex)
- **Status:** Solved

(a) The triangle inequality bounds every finite tail by the corresponding norm sum. Apply 6.S(a) in the complete additive group. For the double family each finite sum of norms is bounded by the product of the two full norm sums by enclosing the indices in a finite rectangle and using submultiplicativity. Thus absolute summability follows by 2.G. Rectangles are cofinal and their sums are products of finite sums by distributivity. Multiplication is continuous by the norm inequality, yielding the formula.

(b) The binomial coefficients are $a_n=(-1)^n\binom{1/2}{n}$, hence $a_0=1$ and for $n\ge1$ the $n-1$ negative factors give negative sign. Squaring the series inside the radius one and comparing coefficients with $1-t$ gives the three convolution values. On $0\le t<1$,

```math
\sum_{n\ge1}(-a_n)t^n=1-\sqrt{1-t}.
```

Each finite sum at one is at most one by taking the limit from below, while the full sum there dominates each value on the right. Thus it equals one and the original series sums absolutely to zero.

(c) Put $z=u-x$. Positive powers have norm at most one, so $y=\sum_{n\ge0}a_nz^n$ converges absolutely. By (a) and grouping by total degree using 6.S(c), (b) gives $y^2=u-z=x$. Since the coefficients sum to zero, $y=\sum_{n\ge1}a_n(z^n-u)$, whose partial sums expand in $x$ with zero constant coefficient.
