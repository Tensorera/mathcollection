# Chapter IV, Theorem 4.1 — Complex linearity of the tangent space

**Label:** Theorem 4.1, complex tangent space

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s04-a-jacobian-criterion-for-nonsingularity.tex#L47)

**Status:** Solved

Suppose $V$ is a smooth real manifold near the origin as in the proof. Nonsingular points are dense there: the open locus where the defining Jacobian has maximal rank is nonempty on an irreducible component in characteristic zero, and its algebraic complement has smaller dimension. At these points the implicit complex mapping theorem makes $T_QV$ a complex subspace. Choose such points $Q_j\to0$.

For a $C^1$ manifold, tangent spaces vary continuously in the real Grassmannian. This follows directly by using the columns of the derivative of a local parametrization as a continuously varying basis. Let $E_j$ be the orthogonal projection onto the translated real tangent space at $Q_j$, and $E$ that onto $T_0V$. Then $E_j\to E$. Multiplication by $i$ preserves each complex tangent space and its real orthogonal complement, so $E_j i=iE_j$. Passing to the limit gives $Ei=iE$. If $v\in T_0V$, then $E(iv)=iEv=iv$, proving $iv\in T_0V$. A real subspace stable under multiplication by $i$ is complex linear.
