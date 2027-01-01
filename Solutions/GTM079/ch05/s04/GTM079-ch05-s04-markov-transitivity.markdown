# §5.4 — Transitivity of two-sided topological Markov chains

**Label:** §5.4 — Transitivity of two-sided topological Markov chains

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s05-remarks.tex#L116)

For a nonempty bilateral Markov shift first discard symbols occurring in no bi-infinite admissible sequence. On the resulting graph, one-sided topological transitivity is equivalent to irreducibility.

Indeed if the shift has a dense forward orbit, apply Theorem 5.9(iii) to the two nonempty cylinders prescribing symbols $i$ and $j$ at zero, in that order along an orbit. Specifically take $V=[i]$ and $U=[j]$ in $T^{-n}U\cap V\ne\varnothing$. Surjectivity holds by the bilateral shift inverse, and $n\ge1$ even when $i=j$. A positive-time visit gives a path of positive length from $i$ to $j$. Conversely enumerate all admissible finite words, repeating each infinitely often. Irreducibility permits a connecting path from the last symbol already written to the first symbol of the next word. This constructs a right-infinite path containing every word arbitrarily far out. Extend it leftward using a cycle through its first vertex. The resulting point has dense forward orbit because every finite cylinder word occurs sufficiently far to the right.

If $X_A$ is empty, there is no dense-orbit point and for positive $k$ the matrix cannot be irreducible, since a positive-length cycle would give a periodic point by repetition. Conversely irreducibility of the original matrix puts every vertex on such a cycle, so the sufficiency direction always holds for positive $k$.

The printed equivalence for an unrestricted matrix fails. For $A=\begin{pmatrix}0&1\\0&1\end{pmatrix}$ every coordinate of a bilateral sequence must be $1$ because every incoming edge ends there. The singleton shift is one-sided transitive but $A$ is reducible.

For the matrix in line 116, $A=\begin{pmatrix}1&0\\1&1\end{pmatrix}$, admissible sequences are the two constants and sequences having one transition from $1$ to $0$. All transition sequences form one bilateral orbit, whose closure also contains both constants by shifting the transition arbitrarily far in either direction. Its forward half misses some transition sequences, each isolated by prescribing its unique adjacent pair $10$. Neither constant has dense orbit. Thus the system is bilaterally transitive but not one-sided transitive.
