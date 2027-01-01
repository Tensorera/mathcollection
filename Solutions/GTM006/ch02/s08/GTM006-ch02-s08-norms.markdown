# Unnumbered verification, Chapter II §8, line 26

[Source](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch02-s08-unitals.tex#L26) · [Norm definition in Chapter I](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch01-s02-skewfields-and-fields.tex#L110-L118)

**Status:** Solved

For a nonidentity involution $\phi$ with fixed field $F$, choose $u\ne u^\phi$. Each $x$ can be written $a+bu$ with $b=(x-x^\phi)/(u-u^\phi)\in F$ and $a=x-bu\in F$. Independence of $1,u$ gives degree two.

The source at line 26 writes $x^{1+\phi}=x-x^\phi$. This differs from the norm $xx^\phi$ used in Chapter I and in the later Hermitian computations. Taken literally the difference vanishes at $1$, so its level set at $1$ is never all of $K^*$, even for $GF(4)$.

For the product norm and $F\subseteq\mathbb R$, a nonsquare $d$ gives the quadratic field $F(\sqrt d)$, with basis $1,1/\sqrt d$ since $1/\sqrt d=\sqrt d/d$. The substitution $\sqrt d\mapsto-\sqrt d$ respects its defining relation and is the nontrivial involution. In the printed coordinates $x+y/\sqrt d$ the product norm is $x^2-y^2/d$, not $x^2-dy^2$. The latter holds in coordinates $x+y\sqrt d$, explaining the discrepancy.

Finally, if every nonzero element has product norm one, then each $a\in F^*$ satisfies $a^2=1$, so $|F|\le3$. For $F=GF(3)$ the quadratic extension is $GF(9)$ and a generator of its order-eight multiplicative group has norm its fourth power, which is not one. For $F=GF(2)$ the extension is $GF(4)$ and every nonzero element has cube one. Thus the exceptional field for the product norm is exactly $GF(4)$, interpreting the printed $K+GF(4)$ as the inequality suggested by line 78.
