# Chapter 16 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L106-L112)

**Status:** Solved

Assume range inclusion and put $M=\{x:\|Tx\|\le1\}$. For every $f\in F^*$ choose $g\in F^*$ with $S^*f=T^*g$. Then $\sup_{x\in M}|f(Sx)|\le\|g\|$. Uniform boundedness applied to $\{j_F(Sx):x\in M\}$ on the Banach space $F^*$ gives a finite positive bound $k$ for $\|Sx\|$ on $M$. If $Tx=0$, every multiple of $x$ lies in $M$, forcing $Sx=0$. Otherwise apply the bound to $x/\|Tx\|$.

Conversely the inequality gives $\ker T\subset\ker S$. For each $f\in F^*$ the rule $Tx\mapsto f(Sx)$ is therefore well-defined and linear, with norm at most $k\|f\|$. Extend it to $g\in F^*$ by Hahn–Banach. Then $S^*f=T^*g$, as required.
