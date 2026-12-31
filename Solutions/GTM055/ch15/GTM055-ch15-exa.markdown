# Chapter 15 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L5-L13)

**Status:** Solved

The single nonzero coordinate gives $\|s_ne_n\|_p=s_n$. Thus $s_n\to\infty$ excludes weakly convergent subsequences by the boundedness of weakly convergent sequences.

For $1<p<\infty$ write $1/p+1/q=1$. Every weak neighborhood of zero contains a basic neighborhood defined by finitely many coefficient vectors $a^1,\ldots,a^k\in\ell_q$ and a common radius $\varepsilon>0$. If no $n^{1/q}e_n$ belonged to it, then for every $n\geq1$ some $j$ would satisfy $|a_n^j|\geq\varepsilon n^{-1/q}$. Consequently

$$\sum_{j=1}^k\sum_{n\geq1}|a_n^j|^q\geq\varepsilon^q\sum_{n\geq1}1/n=\infty,$$

a contradiction. The argument also works after excluding finitely many indices. Thus zero is a weak accumulation point, although no subsequence converges weakly to it. A countable local base would allow selection of a subsequence converging to zero by using successive finite intersections and increasing indices. Therefore the weak topology fails first countability.

The hint incorrectly asserts that a single functional strip always fits inside a weak neighborhood. For example, the simultaneous restrictions $|x_1|<1$ and $|x_2|<1$ cannot contain the kernel of a single functional, since its restriction to the two-coordinate plane has a nonzero kernel. The finite-family argument above proves the desired conclusion.
