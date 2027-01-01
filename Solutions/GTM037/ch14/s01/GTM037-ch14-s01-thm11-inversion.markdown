# Theorem 14.11 — Closure under least inversion (VI)

**Label:** Theorem 14.11 (VI)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L331)

**Status:** Solved

Let $f$ be onto $\omega$ and let $F(u,v)$ syntactically define it in $R$. Define

$$G(x,y)=F(y,x)\wedge\forall t(F(t,x)\to y\le t).$$

For a standard $a$ let $b$ be the least natural with $f(b)=a$. For every $i<b$, uniqueness for $F(\mathbf i,v)$ and distinctness of numerals imply $R\models\neg F(\mathbf i,\mathbf a)$. In any model of $R$, if $F(t,\mathbf a)$ and $t\le\mathbf b$, axiom 14.9(iv) makes $t$ one of $\mathbf0,\ldots,\mathbf b$. The excluded instances leave only $t=\mathbf b$.

For arbitrary $t$ satisfying $F(t,\mathbf a)$, comparability 14.9(v) gives $t\le\mathbf b$ or $\mathbf b\le t$. The first case forces equality, which also gives $\mathbf b\le t$ by the numeral equation $0+b=b$. Thus $G(\mathbf a,\mathbf b)$ holds in every model of $R$.

Conversely if $G(\mathbf a,y)$ holds, apply its universal conjunct to $F(\mathbf b,\mathbf a)$ to obtain $y\le\mathbf b$. The preceding bounded argument forces $y=\mathbf b$. Hence the formula defines the least inverse in the sense of 14.1. Together with the initial functions and composition, the cited recursion-basis theorem 3.48 yields Theorem 14.11.
