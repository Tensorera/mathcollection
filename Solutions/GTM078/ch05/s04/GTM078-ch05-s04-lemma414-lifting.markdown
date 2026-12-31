# V§4 Lemma 4.14, lifting the coordinate witnesses

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s04-three-finite-basis-theorems.tex#L608-L654)

**Label:** V§4 Lemma 4.14, lifting the coordinate witnesses

**Status:** Solved

Suppose the proof has found a coordinate $i$ with $A_i\models\delta_{n_0}(a(i),b(i),c(i),d(i))$. By Definition 4.9 there are terms $p,q\in T_{n_0}^*$, an index $j$, and parameter tuples $\bar e_i,\bar f_i$ in $A_i$ witnessing the indicated inequality.

The projection $A\to A_i$ is onto by subdirectness. Lift each entry of the two parameter tuples to an element of $A$, obtaining $\bar e,\bar f$. Evaluate the two terms

$$t_j(p(a,\bar e),q(c,\bar f),p(b,\bar e)),\qquad t_j(p(a,\bar e),q(d,\bar f),p(b,\bar e))$$

in $A$. Their projections are precisely the unequal witnesses in $A_i$, since projections commute with terms. Thus the terms already differ in $A$. This proves $A\models\delta_{n_0}(a,b,c,d)$. Since the starting quadruple satisfying $\delta_{n_0+1}$ was arbitrary, $A\models\delta_{n_0}^*$, as required.
