# Theorem 4.4 (i)–(ii)

**Label:** Theorem 4.4 (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L140-L186) · [Definition 4.5](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s01-partitions-and-subalgebras.tex#L64-L68)

Let $c_j=m(C_j)>0$ for the positive-mass conditioning atoms and $q_{ij}=m(A_i\cap C_j)/c_j$. Write $q_j$ for this probability vector and $p_i=m(A_i)=\sum_jc_jq_{ij}$. Null atoms may be discarded.

**(i)** We have $H(\mathcal A\mid\mathcal C)=\sum_jc_jH(q_j)$. Each summand is nonnegative, and a probability vector has zero entropy precisely when it is a point mass. Thus the sum is zero exactly when each positive $C_j$ lies modulo zero in one $A_i$. Equivalently every $A_i$ is a union of $C_j$ modulo zero, which says $\widetilde{\mathcal A}\subseteq\widetilde{\mathcal C}$. Conversely this inclusion makes each conditional distribution deterministic. The chain rule gives the equivalent joint-entropy statement.

**(ii)** Strict concavity of $-t\log t$ gives $H(p)\ge\sum_jc_jH(q_j)$, with equality precisely when every $q_{ij}$ for fixed $i$ is independent of $j$. Its common value must then be $p_i$. This says $m(A_i\cap C_j)=m(A_i)m(C_j)$ for every atom pair, including null atoms. Summing over disjoint unions gives independence of the entire algebras. Independence conversely makes each conditional distribution equal to the unconditional distribution and hence gives equality. The chain rule translates the identity into additivity of joint entropy.

The symbol $\mathcal A\in\mathcal C$ on lines 142 and 148 must denote inclusion modulo zero as described there by the atom condition. Literal membership of an algebra in another algebra is not the stated measure-theoretic relation.
