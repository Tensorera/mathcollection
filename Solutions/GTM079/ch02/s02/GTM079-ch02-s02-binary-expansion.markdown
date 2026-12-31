# §2.2 (2)

**Label:** §2.2 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s02-isomorphism-of-measure-preserving-transformations.tex#L12-L20)

Let $D_2$ be the eventually constant binary sequences and $D$ the dyadic rationals in $[0,1)$. Both are countable. Every singleton sequence has probability at most $2^{-n}$ for every $n$, hence zero, so $D_2$ is null. The set $D$ is Lebesgue null. Deleting or prepending a bit preserves eventual constancy, and doubling modulo one preserves dyadic rationality in both directions. Thus both complements are invariant under forward iteration and preimage.

For $a\notin D_2$, the series $\psi(a)=\sum_{j\ge1}a_j2^{-j}$ lies strictly between zero and one. If two expansions first differ at position $j$, the maximum possible compensation from subsequent terms is $\sum_{r>j}2^{-r}=2^{-j}$. Equality requires the two tails to be constant and opposite, which is excluded. Conversely every nondyadic $x$ has digits $a_j=\lfloor2^jx\rfloor-2\lfloor2^{j-1}x\rfloor$. The partial sums equal $2^{-n}\lfloor2^nx\rfloor$ and converge to $x$. These digits cannot be eventually constant. Thus the restrictions are mutually inverse measurable maps, since the series is measurable and each digit function is measurable.

A half-open interval $[r2^{-n},(r+1)2^{-n})$ outside $D$ corresponds exactly to the length-$n$ prefix representing $r$, outside $D_2$. Both have measure $2^{-n}$. These intervals generate the Borel sets, proving measure preservation. On the conull domain, $2\psi(a)=a_1+\psi(T_2a)$ with $0\le\psi(T_2a)<1$, so $S\psi=\psi T_2$.

**Source defect.** The unrestricted series maps the all-ones sequence to $1$, outside $[0,1)$. The assertion on line 18 that it gives the stated global map and identity needs qualification. The full-measure restriction on line 20 resolves this and proves the intended isomorphism.
