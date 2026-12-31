# 4.4.2. Theorem. Induced series

**Label:** 4.4.2. Theorem. Induced series

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s04-ss04-subnormal-series.tex#L58)

**Status:** Solved

Suppose $G_i\trianglelefteq G_{i+1}$ and put $H_i=H\cap G_i$. Conjugation by any $h\in H_{i+1}$ preserves both $H$ and $G_i$, so it preserves $H_i$. Thus $H_i\trianglelefteq H_{i+1}$. If each $G_i$ is normal in $G$, the same argument works for every $h\in H$. Restricting $G_{i+1}\to G_{i+1}/G_i$ to $H_{i+1}$ gives kernel $H_i$, so the induced factor embeds in $G_{i+1}/G_i$.

For $H\trianglelefteq G$ let $q:G\to G/H$ be the quotient map. Since $q(x)^{-1}q(G_i)q(x)=q(x^{-1}G_ix)$, normality in the next term or the whole group passes to the images. The map $G_{i+1}/G_i\to q(G_{i+1})/q(G_i)$ sending $xG_i$ to $q(x)q(G_i)$ is a well-defined epimorphism. Its kernel is $G_i(G_{i+1}\cap H)/G_i$, since $q(x)\in q(G_i)$ exactly when $x\in G_iH$. This also supplies the omitted denominator in the last quotient on line 65.

Induced terms can coincide. Normality here permits equality, with repeated terms removable if strict inclusions are required.
