# §4. Naturality of α, (c)

**Label:** §4. Naturality of α, (c)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s04-the-homology-of-the-tensor-product-of-chain-complexes-the-kunneth-theorem.tex#L50-L72)

Suppose $E$ is $0\to L'\xrightarrow iL\xrightarrow jL''\to0$ and $K\otimes E$ is exact. Choose cycles $x\in K_m$ and $y''\in L''_n$. Lift $y''$ to $y$ and write $\partial y=iy'$. Since $x$ is a cycle,

```math
\partial(x\otimes y)=(-1)^m(1\otimes i)(x\otimes y').
```

It follows that $\partial_{K\otimes E}\alpha=(-1)^m\alpha(1\otimes\partial_E)$. Thus the square commutes for even $m$ and anticommutes for odd $m$. In the odd case it commutes exactly when the common image is annihilated by two.

For a genuine failure take $K=\mathbf Z$ concentrated in degree one. Let $L$ have differential $1:\mathbf Z\to\mathbf Z$ in degrees one and zero, $L'$ its degree-zero subcomplex and $L''$ the quotient. The sequence is degreewise split and its connecting map is the identity on $\mathbf Z$. The tensor connecting map is multiplication by $-1$, so the two routes are distinct.

**Source defect.** The lower left group on line 69 should contain $H_m(K)$ where the displayed diagram writes $H(K)$.
