# EXAMPLE.

**Label:** EXAMPLE.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss04-the-galois-group-of-a-polynomial.tex#L155-L164)

Put $u=\sqrt[4]2>0$. Since $i=(ui)/u$, the splitting field is $F=\mathbf Q(u,ui)=\mathbf Q(u,i)$. Its degree is eight by Eisenstein for $u$ and reality of $\mathbf Q(u)$. Over $\mathbf Q(i)$, $u$ therefore has degree four. Substitution $u\mapsto iu$ fixing $i$ gives an automorphism $r$ because $iu$ is another root of its minimal polynomial. Complex conjugation gives $s(u)=u$, $s(i)=-i$. Thus $r^4=s^2=1$ and $srs=r^{-1}$. The eight distinct maps $r^ks^e$ send $u$ to $i^ku$ and $i$ to $(-1)^ei$ for $0\le k<4$, $0\le e<2$, verifying the table.

With the source's ordering $(u,-u,iu,-iu)$ these generators are $r=(1324)$ and $s=(34)$. To check uniqueness of the Sylow subgroup containing $(34)$, consider the action of $S_4$ on the three pairings of four symbols. Its kernel is $V$ and its image is $S_3$. Each order-eight subgroup contains $V$ and is the inverse image of an order-two subgroup of $S_3$. The image of $(34)$ is a transposition, contained in exactly one such subgroup. Hence the unique order-eight subgroup containing $(34)$ is $\langle r,s\rangle$.
