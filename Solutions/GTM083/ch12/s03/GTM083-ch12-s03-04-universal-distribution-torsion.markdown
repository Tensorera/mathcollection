# 12.4

**Label:** 12.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s03-ex01-exercises.tex#L48)

## Solution

**(a)** At prime level the ordinary distribution relation at zero is $g(0)=\sum_{a=0}^{p-1}g(a/p)$. Canceling $g(0)$ gives $\sum_{a=1}^{p-1}g(a/p)=0$. In the even quotient the two elements indexed by $a$ and $-a$ agree, so this relation is $2\chi=0$.

To show $\chi\ne0$, define a distribution with values in $\mathbb Z/2\mathbb Z$ by assigning one to $1/p$ and $-1/p$, zero at every other argument. It is even. Its sum over the nonzero arguments is zero modulo two, so the only nontrivial prime-level distribution relation is satisfied. The induced homomorphism on the universal even group sends $\chi$ to one. Thus $\chi$ has exact order two.

**(b)** In the odd quotient $g(0)=-g(0)$, so $2g(0)=0$. Define a function to $\mathbb Z/2\mathbb Z$ taking value one at zero and zero elsewhere. It is odd because the negative of one equals one in this target. For each distribution relation $g(x)=\sum_{my=x}g(y)$, the fiber contains zero exactly when $x=0$, in which case zero occurs once. Thus the function satisfies every distribution relation, including those at composite level. By universality it gives a homomorphism carrying $g(0)$ to one. Hence $g(0)$ is nonzero and has order two.
