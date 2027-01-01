# Lemma 2.4. Verification of the contraction identity

**Label:** Lemma 2.4. Verification of the contraction identity

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s02-ex02-exercises.tex#L96-L112)

Write $x=z+a$ with $z\in Z_n$ and $a\in A_n$. The restriction $\partial:A_{n+1}\to Z_n$ is bijective because its kernel is $A_{n+1}\cap Z_{n+1}=0$ and its image equals $B_n=Z_n$. By definition $D_nz$ is the inverse image of $z$ under this restriction, and $D_na=0$. Hence $\partial D_nx=z$.

Also $\partial x=\partial a\in Z_{n-1}$. The inverse restriction defining $D_{n-1}$ takes this element back to $a$, so $D_{n-1}\partial x=a$. Adding yields $\partial D_nx+D_{n-1}\partial x=z+a=x$. Thus the identity is chain homotopic to zero.
