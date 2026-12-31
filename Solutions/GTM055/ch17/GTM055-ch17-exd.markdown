# Chapter 17 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L54)

**Status:** Solved

The domination hypothesis gives $f_n\in L_p$ and $|f_n-f|^p\le2^p|f|^p$ outside a common null set. The left side tends to zero almost everywhere. Dominated convergence gives $\|f_n-f\|_p^p\to0$. For increasing $E_n$ covering the nonzero set of $f$, the functions $f\chi_{E_n}$ converge pointwise to $f$ and are dominated by $|f|$, proving the second assertion.

For density put $A_n=\{1/n\le|f|\le n\}$. These sets increase to the nonzero set of $f$ up to null sets, and $\mu(A_n)\le n^p\|f\|_p^p$. Thus $f\chi_{A_n}\to f$ in $L_p$. On $A_n$ approximate the bounded measurable function $f$ uniformly by a simple function with error less than $1/[n(1+\mu(A_n))^{1/p}]$, extending by zero outside $A_n$. The resulting $s_n$ is integrable and simple, with $\|s_n-f\chi_{A_n}\|_p\le1/n$. The triangle inequality gives $s_n\to f$ in $L_p$. Finite sums of integrable simple functions remain integrable and simple, completing the linear-density assertion.
