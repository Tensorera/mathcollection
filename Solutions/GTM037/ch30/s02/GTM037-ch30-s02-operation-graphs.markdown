# Second-order logic — Eliminating operation variables

**Label:** Second-Order Logic — operation variables

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s02-second-order-logic.tex#L4)

**Status:** Solved

Represent an $m$-ary operation by an $(m+1)$-ary relation $G$ satisfying $\forall\bar x\exists y G(\bar x,y)$ and $\forall\bar x yz((G(\bar x,y)\land G(\bar x,z))\to y=z)$. These conditions give a bijection between operations and allowed graphs. Define a value formula for a term recursively. A variable has value $y$ iff it equals $y$. For an application introduce fresh variables for argument values, require their value formulas and impose the graph relation on them and $y$. For fixed operation symbols use their ordinary equation instead. Translate atomic formulas by existentially supplying these values and applying the original relation or equality. Induction gives unique correct values and preservation of truth. Quantify existentially over graphs with the conditions conjoined, or universally with the conditions as antecedent. Relation variables themselves range over all subsets of the appropriate Cartesian power, with atomic satisfaction given by tuple membership. Thus the translation also works inside arbitrary Boolean and quantifier contexts.
