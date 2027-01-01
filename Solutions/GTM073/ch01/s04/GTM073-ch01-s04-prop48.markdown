# Proposition 4.8.

**Label:** Proposition 4.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss04-cosets-and-counting.tex#L79-L81)

Write $C=H\cap K$. For $h,h'\in H$ one has $Ch'=Ch$ exactly when $h'h^{-1}\in C$. Since $h'h^{-1}$ automatically belongs to $H$, this is equivalent to $h'h^{-1}\in K$, or $Kh'=Kh$. Thus $Ch\mapsto Kh$ is well defined and injective from the right cosets of $C$ in $H$ to those of $K$ in $G$. Consequently $[H:C]\le[G:K]$.

If the target is finite, an injective map into it has equal domain and target cardinalities precisely when it is onto. Surjectivity means that for every $g\in G$ some $h\in H$ satisfies $Kg=Kh$, equivalently $gh^{-1}\in K$. This says exactly that $g=kh$ for some $k\in K,h\in H$. Thus surjectivity is equivalent to $G=KH$, proving the equality criterion.
