# Proposition 3.6.

**Label:** Proposition 3.6.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch07-s02-ss03-determinants.tex#L169-L185)

Fix column $j$. Partition the determinant sum according to the unique $i$ with $\sigma(i)=j$. Removing row $i$ and column $j$ gives a permutation of the remaining ordered indices. Moving row $i$ and column $j$ to the front requires $(i-1)+(j-1)$ swaps, so the original sign equals $(-1)^{i+j}$ times the remaining permutation sign. Each such group of terms therefore sums to $(-1)^{i+j}a_{ij}|A_{ij}|$. Summing over $i$ gives the column expansion. Apply this formula to $A^t$, using $(A^t)_{ji}=(A_{ij})^t$ for deleted minors and transpose invariance, to obtain the row expansion $|A|=\sum_j(-1)^{i+j}a_{ij}|A_{ij}|$.

In the source's equal-row verification the common coefficient $a_{kj}=a_{tj}$ is missing from the two surviving terms. It factors out of their cancelling sum. Also the first replacement row list should run through $X_{k-1}$ before $Y_k$.
