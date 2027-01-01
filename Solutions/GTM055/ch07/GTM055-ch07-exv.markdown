# Chapter 7 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L204)

**Status:** Solved

The uniform limit is measurable up to a null set by taking a common full-measure set for measurable representatives. For a sufficiently large fixed $N$, $|f-f_N|\le1$ everywhere the functions are defined. Since $\mu(X)<\infty$, $|f|\le|f_N|+1$ gives integrability. Moreover

```math
\int_X|f_n-f|\,d\mu\le\mu(X)\sup_{x\in X}|f_n(x)-f(x)|\longrightarrow0.
```

For all the counterexamples take counting measure on $\mathbb N$.

1. Put $f_n(k)=1/k$ for $k\le n$ and zero otherwise. These finitely supported functions converge uniformly to $f(k)=1/k$, with error $1/(n+1)$. The harmonic series diverges, so $f$ is not integrable.
2. Put $f_n=(-1)^n\chi_{\{1,\ldots,n\}}/n$. The supremum norm is $1/n$, so the uniform limit is the integrable zero function. The integrals are $(-1)^n$ and do not converge.
3. Put $f_n=\chi_{\{1,\ldots,n\}}/n$. Again the uniform limit is zero, but every integral equals one. Their limit differs from the integral of the limit.
