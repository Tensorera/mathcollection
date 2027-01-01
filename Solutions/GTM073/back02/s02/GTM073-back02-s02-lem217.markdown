# Lemma 2.17.

**Label:** Lemma 2.17.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s03-appendix-symmetric-rational-functions.tex#L50-L52)

Write $e_j^{(r)}$ for the elementary symmetric polynomial of degree $j$ in the first $r$ variables and $e_0^{(r)}=1$. Separating terms containing $x_{r+1}$ gives $e_j^{(r)}=e_j^{(r+1)}-x_{r+1}e_{j-1}^{(r)}$ for $1\le j\le r$. Start with $e_j^{(n)}=f_j$. Descend from $r=n-1$ to $k$, computing at each stage in increasing order of $j$. The recurrence keeps all results in $K[f_1,\ldots,f_n,x_{r+1},\ldots,x_n]$. At $r=k$ these are exactly the desired $h_j$. In the source's first step the upper index should be $n-1$ unless one explicitly sets $h_n=0$.
