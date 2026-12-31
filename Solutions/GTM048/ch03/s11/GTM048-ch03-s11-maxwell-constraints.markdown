# Theorem 3.11.1, Newtonian constraint verification

**Label:** Theorem 3.11.1, Newtonian constraint verification

[Source](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s11-two-initial-value-theorems.tex#L18) · [Constraint equations](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s11-two-initial-value-theorems.tex#L8) · [Field components](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch03-s04-ss01-charge-current-density.tex#L51) · [Classical equations](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch09-s01-conventions.tex#L21)

**Status:** Solved

Use Cartesian coordinates $(x^1,x^2,x^3,t)$ and the inclusion $\phi(x)=(x,0)$. In the book's normalized wedge convention $F_{i4}=E_i$ and $F_{23}=B_1,F_{31}=B_2,F_{12}=B_3$.

For $(e_1)$ the pullback deletes the terms with $dt$. Its spatial exterior derivative is $2(\partial_1B_1+\partial_2B_2+\partial_3B_3)dx^1\wedge dx^2\wedge dx^3$, evaluated at time zero. Vanishing is exactly the magnetic divergence constraint.

For $(e_2)$ observe that $F^{4i}=E_i$. Equivalently the pulled-back contraction $i(\hat F)\Omega$ is the negative sum of $E_1dx^2\wedge dx^3,E_2dx^3\wedge dx^1,E_3dx^1\wedge dx^2$. The purely spatial terms of $\hat F$ give terms containing $dt$ and disappear. Its derivative is $-(\nabla\cdot E)dx^1\wedge dx^2\wedge dx^3$. Meanwhile $J^4=\sigma$ and $\phi^*i(J)\Omega=-\sigma dx^1\wedge dx^2\wedge dx^3$. Cancelling the common sign and volume factor gives $\nabla\cdot E=4\pi\sigma$ on the initial section.
