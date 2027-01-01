# Remark after Theorem 1.23

**Label:** Remark after Theorem 1.23

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s07-mixing.tex#L331) · [Density criterion](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s07-mixing.tex#L185-L241)

A countable basis makes $L^2(m)$ separable. Enumerate a countable dense family of pairs as $(f_r,g_r)$, $r\ge1$. Put $D_n(f,g)=\langle U_T^nf,g\rangle-\langle f,1\rangle\langle1,g\rangle$ and define

```math
b_n=\sum_{r\ge1}2^{-r}\frac{|D_n(f_r,g_r)|}{1+2\|f_r\|_2\|g_r\|_2}.
```

The summands are bounded by $2^{-r}$. Weak mixing and Theorem 1.23(ii) give vanishing Cesàro means for each summand, so a finite-head and uniformly small-tail argument gives vanishing Cesàro means for $b_n$. The density-zero criterion for bounded nonnegative sequences yields a single density-zero set $J$ outside which $b_n\to0$. Each fixed summand therefore tends to zero there.

For arbitrary $f,g$, approximate them by a pair from the dense family. The estimate $|D_n(f,g)-D_n(u,v)|\le2\|f-u\|_2\|g\|_2+2\|u\|_2\|g-v\|_2$ is independent of $n$, proving the asserted convergence off the same $J$.

Conversely, boundedness of each correlation difference and density zero of $J$ imply that its absolute Cesàro mean tends to zero. Theorem 1.23(ii) gives weak mixing. The limit notation in line 331 means $n\to\infty$ through indices outside $J$.
