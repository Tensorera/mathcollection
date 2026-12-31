# Theorem 14.11 — Closure under composition (V)

**Label:** Theorem 14.11 (V)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L291)

**Status:** Solved

Suppose $F$ syntactically defines an $m$-ary function $f$ and $G_i$ defines the $n$-ary function $g_i$. Using fresh bound variables and capture-avoiding substitution, define

$$H(\bar x,z)=\exists y_0\cdots\exists y_{m-1}\left(\bigwedge_{i<m}G_i(\bar x,y_i)\wedge F(y_0,\ldots,y_{m-1},z)\right).$$

Fix a numeral tuple $\bar a$ and put $b_i=g_i(\bar a)$ and $d=f(\bar b)$. The positive instances of the definitions supply $G_i(\bar{\mathbf a},\mathbf b_i)$ for all $i$ and $F(\bar{\mathbf b},\mathbf d)$. Conjoining and introducing the existential witnesses proves $H(\bar{\mathbf a},\mathbf d)$.

In any model of $R$ satisfying $H(\bar{\mathbf a},z)$, each intermediate witness is forced by the defining uniqueness implication to equal $\mathbf b_i$. Equality replacement gives $F(\bar{\mathbf b},z)$, whose own uniqueness implication forces $z=\mathbf d$. This proves the universal uniqueness clause for the composite. Only the original inputs and output remain free.
