# GTM154 · Chapter 2 · Theorem 2.12

- **Statement:** [Theorem 2.12 and preceding reader prompt](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch01-s03-the-real-number-system.tex)
- **Status:** Solved

The displayed integer formula ends in $p^m$ despite starting the digit indices at one. Taken literally this skips a power (for two digits it would skip $p$, making $p$ itself impossible). The positional formula consistent with (6) is

```math
n=\sum_{j=1}^m\varepsilon_j p^{j-1}.
```

For integer $p\ge2$, divide $n$ by $p$. The unique remainder is the units digit, and iterating on strictly smaller positive quotients terminates at zero. The last remainder is nonzero. Substitution gives the formula and successive remainders force every digit.

For $0\le t<1$ set $r_0=t$, $d_j=\lfloor p r_{j-1}\rfloor$ and $r_j=p r_{j-1}-d_j$. Then $0\le r_j<1$ and $0\le d_j<p$. Iteration gives $t=\sum_{j=1}^n d_jp^{-j}+p^{-n}r_n$, with error tending to zero. Termination yields a fraction with denominator $p^n$, and conversely for such a fraction $r_n$ is integral and hence zero.

At the first difference $j$ the leading discrepancy is at least $p^{-j}$. The entire possible compensation is at most $\sum_{k>j}(p-1)p^{-k}=p^{-j}$. Equality forces a unit digit difference and every subsequent digit of the larger-prefix expansion zero, the other tail constantly $p-1$. Conversely these tails exactly compensate. Thus for a positive terminating expansion one may reduce its last nonzero digit by one and append maximal digits, with no further choices. Splitting off the integer part gives (10), including the same borrowing at the units place for positive integers (reduce the integer part by one). Zero has only the all-zero expansion, so the final two-representation claim must exclude zero if counted as a $p$-adic fraction. Leading zero padding is disregarded.
