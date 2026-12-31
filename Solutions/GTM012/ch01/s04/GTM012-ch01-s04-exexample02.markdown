# GTM012 · §1.4 · Example 2.

- **Statement:** [ch01-s05-examples.tex](../../../../ConvertedLatex%28EN%29/GTM012/chapters/ch01-s05-examples.tex)
- **Status:** Solved

Choose $m$ so $N<2^{m+1}$. Completing the last dyadic block only increases the finite sum, and
```math
\sum_{n=1}^N n^{-2}\le\sum_{j=0}^m\sum_{n=2^j}^{2^{j+1}-1}2^{-2j}
=\sum_{j=0}^m2^{-j}<2.
```
Thus the increasing sequence of partial sums has a finite limit by completeness.
