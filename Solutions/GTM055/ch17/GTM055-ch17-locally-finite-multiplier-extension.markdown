# Chapter 17 · Locally finite extension of Problem G

**Label:** As a matter of fact the result of Problem G holds for any locally finite measure space $(X, \mathbf{S}, \mu)$.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L83)

**Status:** Solved

Use local finiteness in the book's sense that every infinite-measure set contains a measurable subset of finite positive measure. In fact such a set contains finite-measure subsets of arbitrarily large measure. Otherwise let $s<\infty$ be the supremum of their measures and take increasing finite unions approaching $s$. Their union has measure $s$, and the infinite-measure remainder contains another finite positive subset, contradicting the supremum.

If $\{g\ne0\}$ is not sigma-finite, some level set $A=\{|g|\ge1/m\}$ is not sigma-finite. Removing finitely many finite-measure subsets leaves infinite measure. The preceding observation recursively gives disjoint $E_n\subset A$ with $1\le\mu(E_n)<\infty$. For $1<p<\infty$ put $f=\sum_{n\ge1}\chi_{E_n}/(n\mu(E_n))$. Then $\int|f|^p\,d\mu=\sum_n n^{-p}\mu(E_n)^{1-p}<\infty$, whereas $\int|fg|\,d\mu\ge m^{-1}\sum_n1/n=\infty$. For $p=\infty$ the test $f=1$ gives $g\in L_1$ directly. Hence for $p>1$ the hypothesis forces sigma-finite support, and Problem G applied to that support proves the result.

For $p=1$ the word unbounded in the printed observation must mean essentially unbounded. A function unbounded only on a null set need not admit the claimed positive-measure sets. Assuming essential unboundedness, let $A_n$ be any increasing positive thresholds. Recursively choose $b_n\ge A_n$ above the previous upper cutoff. The set $\{|g|\ge b_n\}$ has positive measure. Since $g$ is finite-valued, some finite $c_n>b_n$ gives a positive-measure band $\{b_n\le|g|<c_n\}$. Choose a finite positive-measure subset $E_n$ there by local finiteness. Taking the next lower cutoff above $c_n$ ensures disjointness. Use thresholds $A_n=2^n$ and set $f=\sum_n2^{-n}\chi_{E_n}/\mu(E_n)$. Its integral is $\sum_n2^{-n}<\infty$, while $\int|fg|\,d\mu\ge\sum_n1=\infty$. The contradiction gives $g\in L_\infty$.
