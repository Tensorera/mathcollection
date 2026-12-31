# Chapter 7 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L36)

**Status:** Solved

For counting measure on $\mathbb N$, let $E_n=\{n,n+1,\ldots\}$. Each $E_n$ has infinite measure, but the decreasing intersection is empty and has measure zero. Thus continuity from above can fail.

Now suppose $E_n$ decreases and $\mu(E_k)<\infty$ for some $k$. For $n\ge k$ put $D_n=E_k\setminus E_n$. Then $D_n$ increases to $E_k\setminus\bigcap_n E_n$. Continuity from below and finite subtraction give

```math
\mu(E_k)-\mu\left(\bigcap_n E_n\right)=\lim_{n\to\infty}\bigl(\mu(E_k)-\mu(E_n)\bigr).
```

All the quantities being subtracted are finite because they concern subsets of $E_k$. Cancelling $\mu(E_k)$ proves $\mu(\bigcap_n E_n)=\lim_n\mu(E_n)$.
