# I. Physical statistics. — Brillouin statistics

**Label:** I. Physical statistics. — Brillouin statistics

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-complements-and-details.tex#L31)

**Status:** Solved

Assign labels to levels in $N!/\prod_k n_k!$ ways. In a fixed order of the labels at level $k$, the successive numbers of choices are $g_k-jc$ for $0\le j<n_k$. Multiplication and division by $N!$ give $w=\prod_k[(n_k!)^{-1}\prod_{j=0}^{n_k-1}(g_k-jc)]$. A literal counting interpretation needs nonnegative integer choice counts up to exhaustion. For $c=0,-1,1$ the products are respectively powers, rising factorials and falling factorials, yielding Maxwell–Boltzmann, Bose–Einstein and Fermi–Dirac weights.

The last two weights divided by the first are $\prod_{k,j}(1\pm j/g_k)$, with plus for Bose–Einstein. For fixed occupations these tend to one as the occupied degeneracies grow. More generally, if $\max_k n_k/g_k\to0$, the logarithms are $\pm\sum_k n_k(n_k-1)/(2g_k)+O(\sum_k n_k^3/g_k^2)$ by Taylor expansion. Thus $\sum_k n_k^2/g_k\to0$ suffices. The source's $g_k\gg n_k$ alone does not imply ratio equivalence for growing occupations. With one level, $g=n^2$ gives limits $e^{\pm1/2}$.
