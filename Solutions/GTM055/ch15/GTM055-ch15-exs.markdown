# Chapter 15 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L220)

**Status:** Solved

Write $E_n=M_{\lambda_n}$. The indicated neighborhoods can be chosen inductively because the topology on $E_n$ is the subspace topology from $E_{n+1}$. Choose an open zero-neighborhood in the latter whose intersection with $E_n$ lies in $U_n$, then shrink it to an open absolutely convex neighborhood. The union $A=\bigcup_nU_n$ is balanced since each member is balanced. Every vector lies in some $E_n$ by cofinality and is absorbed by $U_n$, so $A$ is absorbing.

The assertion that the absolutely convex hull $V$ equals the ordinary set sum $\sum_nU_n$ is false. Take every stage equal to $\mathbb R$ and every $U_n=(-1,1)$. Then $V=(-1,1)$ while finite sums of elements of the $U_n$ fill $\mathbb R$. The uniqueness assertion in the hint is also unnecessary. The correct formula is the union of the weighted sums $\sum_{i=1}^N t_iU_i$ over finite $N$, $t_i\geq0$ and $\sum_i t_i\leq1$. Indeed, group an absolutely convex combination according to its stages and absorb coefficient phases into the balanced sets. Convexity combines all terms within each stage.

Now let $x\in V\cap E_1$ and write $x=\sum_{i=1}^Nt_iu_i$ in that formula. If $N>1$ and $t_N>0$, subtracting the earlier terms shows $u_N\in E_{N-1}$. Thus $u_N\in U_N\cap E_{N-1}\subset U_{N-1}$. Merge the last two terms by convexity with combined coefficient $t_{N-1}+t_N$. Zero coefficients may simply be deleted. Repeating reduces the representation to an element of $U_1$ by balancedness. The reverse inclusion is immediate, so $V\cap E_1=U$.

For every stage $M_\lambda$, choose $n$ with $\lambda\leq\lambda_n$. The set $V\cap M_\lambda$ contains the relative neighborhood $U_n\cap M_\lambda$. Proposition 15.13 makes $V$ a zero-neighborhood in $E$. The equality just proved shows that every basic neighborhood in $E_1$ is induced by the ambient topology. Continuity of the inclusion gives the reverse refinement. Finally any prescribed stage can be placed first in an increasing cofinal sequence by successively taking upper bounds with a given countable cofinal sequence. Thus every stage is topologically embedded.
