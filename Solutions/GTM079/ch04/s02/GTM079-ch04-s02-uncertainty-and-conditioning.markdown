# §4.2 — uncertainty and conditional uncertainty (*)

**Label:** §4.2 — uncertainty and conditional uncertainty (*)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L4-L18) · [Definition 4.6](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s02-entropy-of-a-partition.tex#L48)

With natural logarithms and the normalization of Definition 4.6, the uncertainty of a finite experiment with probabilities $p_i$ is $H(p)=-\sum_i p_i\log p_i$, where $0\log0=0$. The latter convention is the continuous extension at zero. The information assigned to a positive-probability outcome is $-\log p_i$, whose expectation is exactly this entropy.

For partitions $\xi=\{A_i\}$ and $\eta=\{B_j\}$, knowledge that $B_j$ occurs changes the probabilities to $q_{ij}=m(A_i\cap B_j)/m(B_j)$ whenever $m(B_j)>0$. These form a probability vector because the $A_i$ partition the space. Before the conditioning outcome is known, the expected remaining uncertainty is

```math
H(\xi\mid\eta)=\sum_{j:m(B_j)>0}m(B_j)H((q_{ij})_i)=-\sum_{i,j:m(B_j)>0}m(A_i\cap B_j)\log q_{ij}.
```

Zero joint probabilities contribute zero by continuity. Conditioning events of probability zero are omitted. In the vector displayed at line 15 the first numerator must use $A_1$, followed by $A_2,\ldots,A_k$. The choice of entropy scale is addressed separately by Theorem 4.1.
