# Theorem 14.11 — The excess function (IV)

**Label:** Theorem 14.11 (IV)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L185) · [Bounded-output verification](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L234)

**Status:** Solved

For $x\in\omega$ let $y=\lfloor\sqrt{x}\rfloor$ and $z=x-y^2$. Then $y\le x$, $z\le2y$ and $x=y^2+z$. Define

$$F(u,v)=\exists w\,[w\le u\wedge v\le w+w\wedge u=w\cdot w+v].$$

The numeral $\mathbf y$ witnesses $F(\mathbf x,\mathbf z)$ in every model of $R$. The equations follow from the ground arithmetic axioms. The two inequalities are witnessed by the numeral differences, using the defining addition equation for $\le$.

For uniqueness fix any model of $R$ satisfying $F(\mathbf x,v)$ with witness $w$. Axiom 14.9(iv) forces $w=\mathbf i$ for some $i\le x$. Ground addition gives $w+w=\overline{2i}$. Applying (iv) again forces $v=\mathbf j$ for some $j\le2i$, which verifies the source's step (6). The remaining equality reduces by ground arithmetic and distinct numerals to $x=i^2+j$. Consequently $i^2\le x<(i+1)^2$, forcing $i=y$ and $j=z$. Thus every model satisfies $\forall v(F(\mathbf x,v)\to v=\mathbf z)$. This is the required numeralwise uniqueness, including possibly nonstandard models.
