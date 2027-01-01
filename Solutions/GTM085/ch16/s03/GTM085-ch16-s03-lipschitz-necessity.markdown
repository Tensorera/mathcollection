# 16.3.9 (necessity of the kernel condition)

**Label:** 16.3.9 (necessity of the kernel condition)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L330)

Use the local modulus norm justified after (16.3.19), or the global norm when the modulus is bounded below away from zero outside small neighborhoods. If $U:C\to\Lambda_\omega$ is an m-operator, composing with the inclusion into $C$ gives $Uf=\mu*f$ for a finite measure $\mu$ by 16.3.2. For each allowed $a$,

$$\|(T_a\mu-\mu)*f\|_\infty\leq\|U\|\omega(a)\|f\|_\infty.$$

The norm of measure convolution on $C$ equals its variation norm by evaluating at zero and using Riesz representation. Hence $\|T_a\mu-\mu\|_M\leq\|U\|\omega(a)\to0$.

Take nonnegative continuous approximate identities $v_j$ of mass one with supports shrinking to zero. Then $\|v_j*\mu-\mu\|_M\leq\int v_j(a)\|T_a\mu-\mu\|_M\,dm(a)\to0$. The measures $v_j*\mu$ have continuous densities. Since $L^1$ is a closed isometric subspace of $M$, $\mu=k\,dm$ with $k\in L^1$. Its translation differences satisfy $\|T_ak-k\|_1\leq\|U\|\omega(a)$, giving (16.3.21) with the same range of increments.
