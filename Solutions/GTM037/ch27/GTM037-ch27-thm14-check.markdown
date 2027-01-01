# Theorem 27.14 — Infinite Ramsey theorem

**Label:** Theorem 27.14

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L246)

**Status:** Solved

If the two classes overlap, assign a set in both to color zero. It suffices to find a homogeneous set for the resulting coloring. For singletons one color occurs infinitely often. Assume the assertion for $n$ and color the $(n+1)$-subsets. Start with $X_0=X$. At stage $i$ choose $x_i\in X_i$ and color the $n$-subsets $U$ of $X_i\setminus\{x_i\}$ by the color of $U\cup\{x_i\}$. By induction choose an infinite homogeneous $X_{i+1}$ therein, of color $c_i$.

Choose infinitely many indices $J$ with the same $c_i=c$. The points $x_i$ are distinct since each is removed before the next stage. In any $(n+1)$-subset of $Z=\{x_i:i\in J\}$ take the least index $i$ occurring. All other points belong to $X_{i+1}$ by nesting, so its color is $c_i=c$. This proves the result.
