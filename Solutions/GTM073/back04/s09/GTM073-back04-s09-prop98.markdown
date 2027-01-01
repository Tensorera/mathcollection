# Proposition 9.8.

**Label:** Proposition 9.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s05-appendix-the-general-equation-of-degree-n.tex#L32-L60)

Let $x_1,\ldots,x_n$ be independent indeterminates and let $e_j$ be their elementary symmetric polynomials. The $e_j$ are algebraically independent over $K$. Indeed, for lexicographic order $x_1>\cdots>x_n$ the leading monomial of $e_j$ is $x_1\cdots x_j$. The leading exponent vector of $\prod_j e_j^{a_j}$ is therefore $(a_1+\cdots+a_n,a_2+\cdots+a_n,\ldots,a_n)$. These vectors uniquely determine the tuples $(a_j)$ by successive subtraction. In a nonzero polynomial expression in the $e_j$, the largest such leading monomial cannot cancel.

Consequently $t_j\mapsto e_j$ gives an isomorphism $K(t_1,\ldots,t_n)\cong K(e_1,\ldots,e_n)$. It sends the general polynomial $T^n-t_1T^{n-1}+\cdots+(-1)^nt_n$ to $\prod_i(T-x_i)$. Its splitting field is $K(x_1,\ldots,x_n)$, since the roots generate this field over the coefficient field. All permutations of the variables give automorphisms fixing the $e_j$, and every automorphism fixing the $e_j$ permutes these distinct roots. Thus the Galois group is $S_n$. Theorem 3.8 transports this identification to the original general polynomial.

By Corollary 9.5 radical solvability implies solvability of $S_n$, which holds precisely for $n\le4$. For $n\ge5$ the subgroup $A_n$ is nonabelian simple. For $n\le4$, the series $1\triangleleft V\triangleleft A_4\triangleleft S_4$ has abelian factors and the smaller symmetric groups embed in $S_4$. In characteristic zero the converse follows from Corollary 9.7, yielding radical solvability exactly for $n\le4$.
