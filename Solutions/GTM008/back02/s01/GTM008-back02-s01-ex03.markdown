# 3.

[Problem List, Section 1](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s01-problem-list-section-1.tex#L19)

**Status:** Solved

Define $0$ by $\forall x\ z\le x$ and $1$ by $\forall x\ x\le z$, with $z$ the element being defined. Define $J(a,b,z)$ by

```math
a\le z\land b\le z\land\forall t\,((a\le t\land b\le t)\to z\le t).
```

Its unique witness is $a+b$, since both summands lie below their sum and any common upper bound $t$ satisfies $(a+b)t=at+bt=a+b$. Reverse the inequalities in $J$ to obtain $D(a,b,z)$ defining $ab$. Indeed $ab$ lies below each factor and $ta=tb=t$ implies $t(ab)=t$. Uniqueness follows from antisymmetry.

Finally $-a$ is the unique $z$ with $J(a,z,1)$ and $D(a,z,0)$, where the constants can be replaced by their order definitions. If $z,w$ both satisfy these conditions, $z=z(a+w)=zw$ and $w=w(a+z)=wz$, so $z=w$. Existence is the Boolean complement axiom.
