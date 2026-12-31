# Chapter 19 · Proposition 19.4 (Cauchy Criterion).

**Label:** Proposition 19.4 (Cauchy Criterion).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L294-L297)

**Status:** Solved

If $s_D\to x$, choose finite $F$ such that $\|s_H-x\|<\varepsilon/2$ whenever $H\supset F$. For finite $D$ disjoint from $F$, $s_D=s_{F\cup D}-s_F$, so $\|s_D\|<\varepsilon$. This implication needs no completeness.

Conversely choose $F$ from the disjoint-tail condition with tolerance $\varepsilon/2$. If $D,H\supset F$ are finite, then $s_D-s_H=s_{D\setminus H}-s_{H\setminus D}$. Both differences of index sets are disjoint from $F$, so the norm is below $\varepsilon$. The net is Cauchy. To see explicitly that it converges in the Banach space, choose increasing finite thresholds $F_n$ making any two later sums differ by less than $2^{-n}$, enlarging them by previous thresholds as needed. The sequence $s_{F_n}$ is Cauchy and converges to some $x$. For $D\supset F_n$, compare $s_D$ with $s_{F_m}$ for $m\ge n$ and pass to the limit to get $\|s_D-x\|\le2^{-n}$. This proves net convergence. The equality sign inside the printed norm is read as defining $s_D$ by its finite sum.
