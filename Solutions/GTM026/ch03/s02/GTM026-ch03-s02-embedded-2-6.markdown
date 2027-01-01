# Chapter 3, Section 2, 2.6 Theories as Monoids.

**Label:** 2.6 Theories as Monoids.

[Source, lines 68–80](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch03-s02-theories-as-monoids.tex#L68)

**Status:** Solved

Use ordinary composition and write $G\otimes F=GF$. For $\alpha:F\Rightarrow F'$ and $\beta:G\Rightarrow G'$ put $(\beta\otimes\alpha)_X=\beta_{F'X}G(\alpha_X)=G'(\alpha_X)\beta_{FX}$. The equality is naturality of $\beta$ at $\alpha_X$. Naturality in $X$ follows by applying naturality of $\alpha$ and $\beta$ in succession. Identity transformations give the identity on $GF$. For a second pair $\alpha',\beta'$ expand the two products and commute $G'(\alpha'_X)$ past $\beta_{F'X}$ by naturality. This gives $(\beta'\beta)\otimes(\alpha'\alpha)=(\beta'\otimes\alpha')(\beta\otimes\alpha)$, proving bifunctoriality. Triple composition is strictly associative on objects and arrows: both expansions with $\delta:H\Rightarrow H'$ give $\delta_{G'F'X}H(\beta_{F'X})HG(\alpha_X)$. Whiskering by the identity functor changes no component. Thus all coherence maps are identities and the coherence diagrams commute.
