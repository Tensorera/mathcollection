# Examples of Sharply 2- and 3-Transitive Permutation Groups — M(q) and its stabilizer

**Label:** Examples of Sharply 2- and 3-Transitive Permutation Groups — M(q) and its stabilizer

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch07-s03-examples-of-sharply-2-and-3-transitive-permutation-groups.tex#L50-L74)

Let $\epsilon(A)$ be zero or one according as the determinant of an invertible matrix $A$ is a square or nonsquare. This depends only on its projective class since a scalar changes the determinant by a square. The transformations in $M(q)$ act on homogeneous coordinates by $v\mapsto A\sigma^{\epsilon(A)}(v)$, with $\sigma$ acting entrywise and $\sigma^2=1$.

Composing two such maps gives matrix part $A\sigma^{\epsilon(A)}(B)$ and automorphism part $\sigma^{\epsilon(A)+\epsilon(B)}$. The field automorphism preserves squares and nonsquares, so the determinant parity of the matrix part is exactly $\epsilon(A)+\epsilon(B)$ modulo two. This proves closure. The identity belongs, and closure in the finite permutation group gives inverses. Thus $M(q)$ is a group.

Since $\sigma$ fixes $\infty$, a member fixes $\infty$ exactly when its matrix has lower-left entry zero. Normalize the lower-right entry to one by a scalar. The resulting determinant is the top-left entry $a$. Hence the stabilizer consists precisely of $x\mapsto ax+b$ for nonzero square $a$ and $x\mapsto ax^\sigma+b$ for nonsquare $a$, as claimed.
