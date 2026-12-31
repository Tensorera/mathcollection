# 15.2.1. Theorem (Birkhoff).

**Label:** 15.2.1. Theorem (Birkhoff).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s15-ss02-an-alternative-approach-to-varieties.tex#L30)

**Status:** Solved

Let $V$ be all laws common to $\mathfrak L$, and use the product and elements $f_j$ in the construction. The map $\theta:F(X)\to\prod_{(w,\mathbf i)}G_{w,\mathbf i}$ with $x_j\mapsto f_j$ has image $\langle f_j:j\in I\rangle$. Every factor satisfies $V$, so $V(F(X))\le\ker\theta$.

Conversely, write any word $a\in F(X)$ using its distinct basis letters, in the form $a=w(x_{i_1},\ldots,x_{i_n})$. If $w\notin V$, the coordinate indexed by $(w,(i_1,\ldots,i_n))$ gives a nonidentity value of $\theta(a)$ by construction. Hence $a\in\ker\theta$ implies $w\in V$, which puts $a$ in $V(F(X))$. The empty word already belongs to that subgroup. Therefore $\ker\theta=V(F(X))$ and the image is isomorphic to $F_V(X)$.

Product closure puts the ambient product in $\mathfrak L$, and subgroup closure puts its generated subgroup there. Both closures are used in this step. Every group satisfying $V$ is an epimorphic image of a relatively free group on a generating set, so quotient closure puts it in $\mathfrak L$. The reverse inclusion holds by definition of $V$. As usual the class is assumed nonempty or closure includes the empty product.
