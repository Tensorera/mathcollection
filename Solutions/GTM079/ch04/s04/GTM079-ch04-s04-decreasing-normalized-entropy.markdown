# Theorem 4.10

**Label:** Theorem 4.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L88-L114) · [Conditional entropy properties](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L44-L68)

Define $a_n=H(\bigvee_{i=0}^{n-1}T^{-i}\mathcal A)$, $a_0=0$, $b_0=H(\mathcal A)$ and $b_j=H(\mathcal A\mid\bigvee_{i=1}^jT^{-i}\mathcal A)$ for $j\ge1$. The chain rule separates the initial observation from the later $j$ observations. Those later observations are the inverse image of the length-$j$ block, so they have entropy $a_j$. Therefore $a_{j+1}=a_j+b_j$.

Starting from $a_1=b_0$, induction gives $a_n=\sum_{j=0}^{n-1}b_j$. As the conditioning algebra increases with $j$, the nonnegative $b_j$ are nonincreasing. In particular $b_n\le a_n/n$, and hence

```math
\frac{a_{n+1}}{n+1}=\frac{a_n+b_n}{n+1}\le\frac{a_n}{n}.
```

The normalized entropies decrease and are bounded below by zero. Their limit is $h(T,\mathcal A)$ by definition. The displayed induction formula on line 93 is damaged. The chain rule gives a join on the left and a sum with positive signs of conditional entropy terms on the right, as also printed in §4.5 line 159.
