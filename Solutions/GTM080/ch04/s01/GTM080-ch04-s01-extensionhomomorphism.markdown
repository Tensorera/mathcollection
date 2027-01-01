# The Injective Property of Divisible Abelian Groups

**Label:** The Injective Property of Divisible Abelian Groups — verification of β₁

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s04-the-injective-property-of-divisible-abelian-groups.tex#L38-L40)

In the nontrivial intersection case, let $m$ be the least positive integer with $mx\in L$, and choose $g_1$ with $mg_1=\beta(mx)$. Division by $m$ gives a representation $l+tx$ with $l\in L$ and $0\le t<m$ for every element of $M=L+\langle x\rangle$. If two such expressions agree, $(t-t')x\in L$ and $|t-t'|<m$, so minimality forces $t=t'$ and then $l=l'$. Thus $\beta_1(l+tx)=\beta(l)+tg_1$ is well-defined.

For $l+tx,l'+t'x\in M$ write $t+t'=qm+r$ with $0\le r<m$. The image of their sum is

```math
\beta(l+l'+qmx)+rg_1=\beta(l)+\beta(l')+qmg_1+rg_1=\beta(l)+tg_1+\beta(l')+t'g_1.
```

This proves additivity, and taking $t=0$ proves extension of $\beta$. In the other case $L\cap\langle x\rangle=0$, projection of the direct sum onto $L$ followed by $\beta$ is already the required extension.
