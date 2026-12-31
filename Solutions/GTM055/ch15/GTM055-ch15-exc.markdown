# Chapter 15 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L23)

**Status:** Solved

Let $M=\sup_n\|x_n\|_p$. For each $m$, coordinate convergence gives $\sum_{j=0}^m|x(j)|^p=\lim_n\sum_{j=0}^m|x_n(j)|^p\leq M^p$. Taking the supremum over $m$ proves $x\in\ell_p$ and $\|x\|_p\leq M$.

Let $a\in\ell_q$, with $q$ conjugate to $p$. The pairing of $a$ with $x_n-x$ over coordinates zero through $m$ tends to zero for fixed $m$. By Hölder the remaining pairing has modulus at most $2M(\sum_{j>m}|a_j|^q)^{1/q}$, which tends to zero independently of $n$. Therefore every functional in $(\ell_p)^*=\ell_q$ converges on $x_n$ to its value on $x$. This is weak convergence.
