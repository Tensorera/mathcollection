# Chapter 11 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L21)

**Status:** Solved

For $x\in\ell_p$ each $|x_j|\le\|x\|_p$, so $\sum_j|x_j|^{p'}\le\|x\|_p^{p'-p}\sum_j|x_j|^p<\infty$. This proves the linear inclusion. Every $x\in\ell_{p'}$ is the $p'$-norm limit of its finite truncations, which belong to $\ell_p$, proving density.

The sequence $x_j=(j+1)^{-1/p}$ lies in $\ell_{p'}$ since $p'/p>1$, while its $p$th power sum is harmonic. Its truncations are Cauchy in the $p'$-norm on $\ell_p$ but cannot have a limit there, because their unique limit in the ambient metric is $x$. This proves incompleteness.
