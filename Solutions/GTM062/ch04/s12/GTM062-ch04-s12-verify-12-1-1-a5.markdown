# 12.1.1. Theorem (Galois). Conjugacy classes of A₅

**Label:** 12.1.1. Theorem (Galois). Conjugacy classes of A₅

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss01-the-alternating-groups.tex#L22)

**Status:** Solved

The nonidentity even cycle types on five letters are a three-cycle, two disjoint transpositions, and a five-cycle. Their numbers are respectively $\binom53\cdot2=20$, $5\cdot3=15$, and $4!=24$.

The centralizer of a three-cycle in $\mathbf S_5$ consists of its powers and an independent permutation on the other two letters. Its intersection with $\mathbf A_5$ has order three, giving a class of size $60/3=20$. A double transposition has an odd centralizing transposition, so its symmetric-group class does not split upon restriction to $\mathbf A_5$. Indeed an odd conjugator can be made even by multiplying on the left by that odd centralizer element. Thus this class has size fifteen. The centralizer of a five-cycle is its cyclic group, entirely even, giving alternating-group classes of size $60/5=12$. There are two such classes.

A normal subgroup contains the identity and is a union of whole classes. Its possible orders are therefore $1+20r+15s+12t$ for $r,s\in\{0,1\}$ and $t\in\{0,1,2\}$. These give $1,13,25,16,28,40,21,33,45,36,48,60$. Only one and sixty divide sixty. Lagrange's theorem proves simplicity.

**Source defects.** Line 42 attributes order sixty to $\mathbf A_4$ instead of $\mathbf A_5$. The group $\mathbf A_4$ has order twelve. On line 30 the centralizer has order three, so the equality to three requires cardinality bars.
