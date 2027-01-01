# Chapter 13 · Lemma 13.2.

**Label:** Lemma 13.2.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L367-L395)

**Status:** Solved

Choose $E_\varepsilon\subset V$ and let $a_n=\varepsilon2^{-n}$ for $n\geq1$. Lemma 13.1 gives positive radii $b_n$ with $F_{b_n}\subset\overline{T(E_{a_n})}$. Replacing each by $\min(b_n,2^{-n})$ preserves this inclusion and makes the radii tend to zero.

For $|y|<b_1$ put $r_0=y$. Inductively choose $x_n\in E_{a_n}$ so that $r_n=r_{n-1}-Tx_n$ has $|r_n|<b_{n+1}$, using the inclusion at stage $n$. The series of $x_n$ is Cauchy by the triangle inequality and converges in $E$ to $x$ with $|x|\leq\sum a_n=\varepsilon$. By continuity $Tx=\lim_n(y-r_n)=y$. Hence the open ball of radius $b_1$ lies in $T(V)$.
