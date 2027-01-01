# Chapter III, §1, embedded verification that the residue classes form a field

**Label:** Chapter III, §1, embedded verification that the residue classes form a field

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s01-finite-fields.tex#L44)

**Status:** Solved

Define $[a]+[b]=[a+b]$ and $[a][b]=[ab]$ modulo $p$. If representatives are changed by multiples of $p$, the sum changes by a multiple of $p$, and so does the product by $ab-a'b'=a(b-b')+b'(a-a')$. The integer ring laws therefore descend to the residue classes, with identities $[0],[1]$ and additive inverse $[-a]$.

For $[a]\ne[0]$, primality of $p$ gives $\gcd(a,p)=1$. Bézout's identity yields $au+pv=1$ with integral $u,v$, so $[u]$ is a multiplicative inverse of $[a]$. The division algorithm gives exactly the $p$ distinct representatives $0,\ldots,p-1$. Thus the quotient is a field of $p$ elements.
