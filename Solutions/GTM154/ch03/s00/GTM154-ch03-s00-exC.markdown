# GTM154 · Chapter 3 · C.

- **Statement:** [ch03-ex01-problems.tex · C.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch03-ex01-problems.tex)
- **Status:** Solved

Starting with $Y$, insert the $x_i$ successively. In the current basis expansion of $x_i$ some remaining original basis vector has nonzero coefficient, since otherwise the earlier $x$'s span it. Replace that vector by $x_i$. Solving for the removed vector proves spanning, and expanding any dependence in the old basis forces the new coefficient zero by the removed coordinate, then all others zero. Thus there are at most $n$ steps and the $n-m$ survivors give $Z$.

An independent set larger than $n$ would contain $n+1$ independent vectors. Thus any other basis is finite and exchanging roles gives equal sizes. An $n$-dimensional subspace already has a basis spanning the ambient space by the equal-size case.
