# IX.2, categorical product verification

**Label:** IX.2, categorical product verification

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch09-algebraic-varieties.tex#L112-L120)

On an affine chart $U\times V$ both projections are morphisms because their pullbacks send $a$ to $a\otimes1$ and $b$ to $1\otimes b$. Thus the projections are morphisms globally. Given morphisms $\alpha:T\to R$ and $\beta:T\to S$, the only possible pairing is $t\mapsto(\alpha(t),\beta(t))$. Around each point choose affine target patches $U,V$ and an affine source patch $W\subseteq\alpha^{-1}(U)\cap\beta^{-1}(V)$. The algebra map $\mathcal P(U)\otimes\mathcal P(V)\to\mathcal P(W)$ sending $a\otimes b$ to $(a\circ\alpha)(b\circ\beta)$ realizes the pairing on $W$. These local morphisms agree pointwise, hence glue. This proves existence and uniqueness.
