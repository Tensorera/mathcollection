# Proposition 3.15 — canonical symbol for vector bundles

**Label:** Proposition 3.15 — canonical symbol for vector bundles

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L453) · [Generalization left to the reader](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L205)

Choose source and target frames over a coordinate chart. Apply the scalar construction to each entry of a local operator matrix $P$. This gives a smooth homogeneous matrix $S(x,\xi)$, independent of the local representatives. To verify frame covariance, suppose the frames change by smooth invertible matrices $A(x)$ on the input and $B(x)$ on the output. The new operator on coordinate columns is $B^{-1}PA$.

The action of multiplication on the output gives the principal factor $B(x)^{-1}$. For the input use a test column $a(z)e^{it z\cdot\xi}e$ with $a(x)=1$. Multiplication by $A$ replaces the amplitude by the smooth compactly supported column $a(z)A(z)e$. The oscillatory limit for each entry of $P$ evaluates this column at $x$, giving $S(x,\xi)A(x)e$. The same result follows by reducing the localized amplitude $p(x,\xi)A(z)$ in Proposition 3.10. Hence the transformed matrix is $B(x)^{-1}S(x,\xi)A(x)$.

For a simultaneous coordinate change $x=F(y)$ additionally replace the covector by $DF(y)^{-t}\eta$, entrywise by the scalar coordinate theorem. These are exactly the transformation laws for a linear map from $E_x$ to $F_x$ depending on a cotangent vector. The local matrices consequently glue to a smooth degree-$m$ homogeneous section of $\operatorname{Hom}(\pi^*E,\pi^*F)$. Entrywise linearity proves the assertion.
