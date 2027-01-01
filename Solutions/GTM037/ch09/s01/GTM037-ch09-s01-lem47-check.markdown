# Lemma 9.47 (4)–(5)

**Label:** Lemma 9.47 (4)–(5)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L745) · [Alternating construction](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L700)

**Status:** Solved

For $t\subseteq n$ write $u_t=\prod_{k\in t}x_k\prod_{k\in n\setminus t}(-x_k)$, with $v_t$ defined similarly from $y$. For $n=0$ the single empty product is one. Passing to $n+1$ replaces each $u_t$ by two pieces $u_tx_n$ and $u_t(-x_n)$ whose join is $u_t$. Induction gives $\sum_{t\subseteq n}u_t=1$ and likewise for $v_t$.

Take $m=\max(i,j)+1$. Multiplying the partition of one by $x_i(-x_j)$ leaves exactly the terms with $i\in t$ and $j\notin t$. The same condition must be used for $y_i(-y_j)$. The source's second expansion incorrectly prints $j\in t$. By (3), corresponding surviving terms vanish simultaneously. A finite join is zero precisely when each summand is zero, so $x_i(-x_j)=0$ iff $y_i(-y_j)=0$. This is (4), using $u\le v$ iff $u(-v)=0$.

For (5), $x_0=a_0$. At every even stage $2i$ the construction selects the first still missing member of the $a$ enumeration. Assuming all $a_j$ for $j<i$ have appeared by the preceding even stages, either $a_i$ is already present or it is selected now. Thus $a_i$ occurs by stage $2i$. At odd stage $2i+1$ the identical argument applies to the $b$ enumeration, starting with the first missing $b$ at stage one. This proves (5), even if enumerations repeat.

The relation $x_i\mapsto y_i$ is well-defined and injective because equality is the conjunction of both order comparisons in (4). It is total and onto by (5). The two directions of order preservation give a Boolean isomorphism, since joins, meets, bounds and complements are determined by the order.
