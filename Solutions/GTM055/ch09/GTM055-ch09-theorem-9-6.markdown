# Chapter 9 · Theorem 9.6 (Radon–Nikodym Theorem).

**Label:** Theorem 9.6 (Radon–Nikodym Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L507-L539)

**Status:** Solved

In the finite-$\mu$ reduction, for rational $0<r<s$ the inequalities on $A_r\setminus A_s$ imply $(s-r)\mu(A_r\setminus A_s)\le0$. Thus this difference is null for both measures. For real $t>0$ write $B_t=\bigcup_{0<r<t,\ r\in\mathbb Q}A_r$. On any measurable subset of $A_r$ with $r<t$ we have $v\le r\mu\le t\mu$. Disjointize the countable union and sum these inequalities on the intersections with any measurable subset of $B_t$. This proves positivity for $t\mu-v$. On any measurable $E\subset X\setminus B_t$ we have $v(E)\ge r\mu(E)$ for every rational $r<t$. Letting $r\uparrow t$ proves negativity. Hence these are Hahn sets.

Monotonicity gives $\bigcup_{0<t<u}B_t\subset B_u$. Conversely membership in $A_r$ for $r<u$ gives membership in $B_t$ for any $r<t<u$. Thus equality holds. For the infimum function in the text, $f(x)<t$ exactly when $x\in B_s$ for some $s<t$, equivalently $x\in B_t$. This proves measurability. On $B_{t_i}\setminus B_{t_{i-1}}$ we have $t_{i-1}\le f<t_i$, and the Hahn inequalities bound $v$ on its subsets between $t_{i-1}\mu$ and $t_i\mu$ as well, taking $B_0=\varnothing$. These are the bounds used in the subsequent partition estimate.
