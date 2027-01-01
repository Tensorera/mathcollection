# Remark after Theorem 4.28

**Label:** Remark after Theorem 4.28

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L26)

With $0\log0=0$, the function $H(p)=-\sum_{i=1}^np_i\log p_i$ is continuous on the closed probability simplex. It is nonnegative, vanishes at every vertex and has maximum $\log n$ at the uniform vector by strict concavity. For $n\ge2$, the path

```math
p(t)=\left(1-t+\frac tn,\frac tn,\ldots,\frac tn\right),\qquad 0\le t\le1,
```

connects a vertex to the uniform distribution. Continuity and the intermediate value theorem show that every value in $[0,\log n]$ occurs. Positive values can be obtained with $t>0$, so every coordinate is positive.

Given $x>0$, choose an integer $n\ge e^x$. Some vector on this path has entropy $x$, and its two-sided Bernoulli shift has entropy $x$ by the independent-coordinate calculation. The value zero is realized by a one-state shift, and infinite entropy by a nonatomic base.

**Source defect.** The domain on line 26 explicitly permits $p_i=0$. Its claimed image $(0,\log n]$ omits the value zero achieved at a vertex. The exact image of the printed domain is $[0,\log n]$, including the singleton case $n=1$. The positive-entropy existence conclusion remains valid.

Indeed the join of $k$ consecutive translates of the coordinate partition has entropy $kH(p)$ by independence, and all integer translates generate the product algebra, so the finite generator theorem gives equality with system entropy. For a nonatomic base the same lower bound applied to equiprobable partitions of arbitrarily large size suffices.
