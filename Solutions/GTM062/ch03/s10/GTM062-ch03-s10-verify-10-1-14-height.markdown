# 10.1.14. Theorem (Prüfer's Second Theorem). Purity of the cyclic lift

**Label:** 10.1.14. Theorem (Prüfer's Second Theorem). Purity of the cyclic lift

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L122) · [Height and purity](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L62)

**Status:** Solved

Write $a=a_1$ of order $p$, let $h=h_1$ be its finite height, and choose $b=b_1$ with $p^h b=a$. Here height is the largest exponent for which the equation has a solution, as required by the choice of $b$. Then $|b|=p^{h+1}$.

Every nonzero $z\in\langle b\rangle$ has the form $up^j b$ with $0\le j\le h$ and $p\nmid u$. It has height exactly $j$ in $G$. It is already a $p^j$-multiple. If $p^{j+1}x=z$, multiplying by $p^{h-j}$ gives $p^{h+1}x=ua$. Choose $v$ with $vu\equiv1\pmod p$. Then $p^{h+1}(vx)=a$, contradicting the height of $a$. Higher powers are therefore impossible as well. Whenever $p^r x=z$ is soluble, $r\le j$ and $up^{j-r}b$ is a solution in $\langle b\rangle$. The zero case is immediate. Exercise 10.1.8 proves purity.

Theorem 10.1.12 now gives $G=\langle b\rangle\oplus B_1$. For clarity, its use of Exercise 10.1.11 on line 108 requires the quotient $(G/nG)/(B/nG)$ in that proof to decompose into cyclic summands. This follows because that quotient is killed by $n$, so its primary components have bounded exponent and Theorem 10.1.5 applies to each. Decomposability of $G/nG$ alone would not supply the stated hypothesis of Exercise 10.1.11.

In the present decomposition, the elements of $\langle b\rangle$ killed by $p$ form $\langle a\rangle=A_1$. Projecting $A_2$ to this cyclic summand therefore gives values in $A_1\subseteq A_2$, so $A_2=A_1\oplus(A_2\cap B_1)$. The latter intersection has order $p$ by the given index. Heights of its elements in $B_1$ and $G$ agree by projection of solutions onto $B_1$. Its nonzero elements are unit multiples of each other modulo $p$, so they have the same height, establishing the next step of the construction.
