# Proposition 27.16. — Testing indiscernibility on increasing tuples

**Label:** Proposition 27.16.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L284)

**Status:** Solved

(i) implies (ii) because strictly increasing tuples of the same length have the same order pattern. Conversely suppose $x,y$ have matching strict comparisons. Equality is determined by absence of both strict comparisons, so they also have matching repetitions. List the distinct entries of each in increasing order as $x',y'$ of common length $m$. There is one map $s:n\to m$ with $x_i=x'_{s(i)}$ and $y_i=y'_{s(i)}$ for every $i$.

Given an $n$-variable formula $\varphi$, rename bound variables away from the target variables and substitute $v_{s(i)}$ simultaneously for each free $v_i$, obtaining $\theta$. Then $B\models\varphi[x]$ iff $B\models\theta[x']$, and likewise for $y,y'$. By (ii) the increasing tuples agree on $\theta$. This transfers $\varphi$ and proves (i), including the vacuous empty-tuple case.
