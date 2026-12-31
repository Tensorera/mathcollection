# Chapter IX, §10, verification of the finite rank description and recovery of the total subspace

**Label:** Chapter IX, §10, verification of the finite rank description and recovery of the total subspace

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch09-ex06-exercises.tex#L146)

**Status:** Solved

Write $V=\mathfrak R$, $D=\mathfrak R'$, and $L_D=\mathfrak L(D\mid V)$. A sum $F=\sum_i\phi_i\times u_i$ with $\phi_i\in D$ has finite rank and satisfies $fF^*=\sum_i\phi_i f(u_i)\in D$ for every $f\in V^*$. Conversely, if $F\in L_D$ has finite rank, choose a basis $u_i$ of its image and complementary $g_i\in D$. Then $xF=\sum_i g_i(xF)u_i$, so $F=\sum_i(g_iF^*)\times u_i$ with all coefficients in $D$. This proves $\mathfrak F(D\mid V)=D\times V$.

For any intermediate ring $\mathfrak F(D\mid V)\subseteq A\subseteq L_D$, its finite rank part is exactly $\mathfrak F(D\mid V)$. The first computation shows that the sum in (7) is contained in $D$. For $V\ne0$ choose $u\ne0$ and $f\in V^*$ with $f(u)=1$. Each $\phi\in D$ is $f(\phi\times u)^*$, so belongs to that sum. The zero space is immediate. Thus (7) recovers $D$ uniquely, including for the intermediate ring obtained from the preceding density theorem.
