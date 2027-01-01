# The reader will immediately verify that $U_{(\mathbf{C})}$ is in fact a vector space of dimension $n$ over $\mathbf{C}$.

**Label:** The reader will immediately verify that $U_{(\mathbf{C})}$ is in fact a vector space of dimension $n$ over $\mathbf{C}$.

[Source](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch01-s05-the-ground-field.tex#L71) · [Operations](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch01-s05-the-ground-field.tex#L62)

**Status:** Solved

Choose a real basis $u_1,\ldots,u_n$ of $U$ and write $a=\sum a_ju_j$, $b=\sum b_ju_j$. The map $T(a,b)=(a_j+ib_j)_{j=1}^n$ is a bijection onto $\mathbf C^n$ since real and imaginary parts recover the two coordinate lists. Pairwise addition carries to coordinatewise addition. For $z=x+iy$, the $j$th coordinate of $T(z(a,b))$ is $(xa_j-yb_j)+i(xb_j+ya_j)=z(a_j+ib_j)$. Thus the stated operations correspond exactly to those of $\mathbf C^n$. All vector space identities follow by injectivity of $T$, and the pairs $(u_j,0)$ correspond to the standard complex basis. Hence the complex dimension is $n$, also when $n=0$.
