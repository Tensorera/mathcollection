# 12.1.1. Theorem (Galois). The case n ≥ 7

**Label:** 12.1.1. Theorem (Galois). The case n ≥ 7

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s12-ss01-the-alternating-groups.tex#L54)

**Status:** Solved

Let $1\ne x\in H\trianglelefteq\mathbf A_n$. Choose $i$ moved to $j$ by $x$ and take two further distinct symbols $k,l$. The three-cycle $y=(jkl)$ fixes $i$ but moves $j$, so $x$ and $y$ do not commute. Then $z=y^{-1}x^{-1}yx$ belongs to $H$ by normality, is nonidentity, and is the product of two three-cycles. Its support has size at most six.

Choose six letters containing that support, and let $L$ be the alternating group on them fixing all other letters. Then $1\ne z\in H\cap L\trianglelefteq L$. The established simplicity of $L\simeq\mathbf A_6$ implies $L\le H$, so $H$ contains a three-cycle.

Any three-cycle can be carried to any other by a permutation of the letters. If a chosen conjugator is odd, multiply it on the left by a transposition on two letters outside the source cycle. This centralizes that cycle and corrects parity. Hence all three-cycles are conjugate in $\mathbf A_n$ for $n\ge5$. They generate $\mathbf A_n$, proving $H=\mathbf A_n$.
