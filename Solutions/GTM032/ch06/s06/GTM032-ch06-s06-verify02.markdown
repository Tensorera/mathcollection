# Chapter VI, §6 — Polynomial versus rational sums of squares

**Label:** Chapter VI, §6, question on polynomial sums of squares

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex06-exercises.tex#L91)

**Status:** Solved

For one variable let $k$ be a subfield of the reals and write $P=\sum_i(A_i/d)^2$ with a common polynomial denominator of minimum degree. Use the dot product on polynomial vectors and write $A=dQ+B$, with each $\deg B_i<\deg d$. If $B=0$ the claim follows. Otherwise $B\cdot B$ is nonzero by formal reality and divisible by $d$ because $A\cdot A=d^2P$. Write $B\cdot B=dE$ with $\deg E<\deg d$. Expanding gives $2Q\cdot B+E=d(P-Q\cdot Q)$. Reflect $A/d$ in the hyperplane perpendicular to $B$, using $v\mapsto v-2(v\cdot B)B/(B\cdot B)$. This preserves the sum of squares and sends $A/d$ to $Q-(P-Q\cdot Q)B/E$, contradicting minimality. Thus a polynomial representation exists.

For two variables take $M=1+x^4y^2+x^2y^4-3x^2y^2$. Direct expansion gives $(x^2+y^2)M=[xy(x^2+y^2-2)]^2+[x(y^2-1)]^2+[y(x^2-1)]^2$. Since $1/(x^2+y^2)=(x/(x^2+y^2))^2+(y/(x^2+y^2))^2$, multiplication gives a rational sum of squares.

Suppose $M=\sum h_i^2$ over the reals. Highest homogeneous parts cannot cancel in a sum of squares, so $\deg h_i\le3$. Likewise $\deg_x h_i,\deg_y h_i\le2$. Evaluating on either coordinate axis gives a sum of polynomial squares equal to $1$, forcing each restriction to be constant. Therefore each $h_i$ is a linear combination of $1,xy,x^2y,xy^2$. The coefficient of $x^2y^2$ in the sum of their squares is a sum of squares of the $xy$ coefficients, contradicting $-3$. Extra variables can be set to zero, extending the counterexample to every $n\ge2$.
