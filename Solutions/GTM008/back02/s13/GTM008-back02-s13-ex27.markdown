# 27.

[Problem List, Section 13](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s13-problem-list-section-13.tex#L20) · [Supremum of a name](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch16-the-maximum-principle.tex#L467)

**Status:** Solved

For raw names either displayed class is a set exactly when it is empty. Indeed, given any witness $v$, adjoin to its graph a fresh domain element $\check\xi$ of coefficient zero for arbitrarily large ordinals $\xi$. The resulting names agree with $v$ with value one by the membership recursion, so have the same membership value in $u$. Their ranks are unbounded, which is impossible for a set.

Put $s=\bigvee_{x\in\operatorname{dom}u}u(x)$. Every membership value is at most $s$, and a positive coefficient $u(x)$ yields $[x\in u]\ge u(x)>0$. Thus the second class is a set exactly when $s=0$, equivalently $[u=\check0]=1$.

For the first class the exact condition without any choice assumption is that there be no name $v$ with $\bigvee_x u(x)[v=x]=1$. In the usual setting with choice this is equivalent to $s<1$. Necessity of $s=1$ for a witness is immediate. For sufficiency when $s=1$, well-order the domain as $x_\xi$ and put $c_\xi=u(x_\xi)\wedge-\bigvee_{\eta<\xi}u(x_\eta)$. These disjoint coefficients join to one by induction on initial segments. Mix the $x_\xi$ by taking on the union of their domains the coefficient $\bigvee_\xi c_\xi x_\xi(z)$, treating missing entries as zero. On $c_\xi$ the resulting $v$ agrees with $x_\xi$, so $[v\in u]\ge\bigvee_\xi c_\xi=1$. The class is then proper by the padding argument.
