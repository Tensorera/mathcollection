# The ordering S' — Verification of the construction

**Label:** S'

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch20-chapter-20-nonstandard-mathematics.tex#L26)

**Status:** Solved

Partition $A'$ into the initial block of triples $(i,0,0)$ and the blocks $B_a=\{(m,a,1):m\in\mathbb Z\}$ for $a\in A$. The first block has the natural-number order. Each $B_a$ has the integer order. All elements of the first block precede all other blocks, and two different integer blocks are ordered according to their indices in $(A,S)$.

Reflexivity and comparability follow from the corresponding properties within blocks and on the set of indices. Two mutually comparable elements in both directions must belong to the same block by antisymmetry of the index order, and then are equal by antisymmetry within that block. For transitivity the three block indices are nondecreasing. If the first and last differ, their order determines the result. If they coincide, all three elements lie in one block and internal transitivity applies. Thus $S'$ is a linear order. Since $\mathbb Z$ has order type $\omega^*+\omega$, its order type is $\omega+(\omega^*+\omega)\cdot\theta$.
