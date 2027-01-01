# 10.

**Label:** 10.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex02-exercises.tex#L68-L72)

(a) Write $A_n=p^nG\cap G[p]$. Both groups in the intersection are subgroups, and $p^{n+1}G\subseteq p^nG$. Hence $A_{n+1}\le A_n$.

(b) Every element of $A_n$ is killed by $p$, so its quotient $A_n/A_{n+1}$ is also killed by $p$. Integer multiplication therefore defines scalar multiplication over $\mathbf F_p$. Choosing a basis of this finite vector space gives an additive isomorphism with $\mathbf Z_p^k$ for some $k\ge0$.

(c) Decompose $G=\bigoplus_i C_i$ with $C_i\cong\mathbf Z_{p^{a_i}}$. Images under multiplication, kernels and intersections are coordinatewise. In $C_i$ the group $p^nC_i\cap C_i[p]$ equals the unique subgroup of order $p$ when $n<a_i$, and equals zero when $n\ge a_i$. Consequently its contribution to $A_n/A_{n+1}$ is one copy of $\mathbf Z_p$ exactly when $a_i=n+1$, and is zero otherwise. Thus $k$ is precisely the number of cyclic summands of order $p^{n+1}$.
