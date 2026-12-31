# §5. Naturality of the Bockstein operator

**Label:** §5. Naturality of the Bockstein operator

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s05-coefficient-homomorphisms-and-coefficient-exact-sequences.tex#L65-L76)

Write $h,k$ also for the coefficient maps on chains. For a map of pairs $f$, the induced chain maps commute with $h,k$ and with differentials. If $kz=z''$ and $\partial z=hz'$ on relative chains, then $kf_\#z=f_\#z''$ and $\partial f_\#z=hf_\#z'$. Hence $f_*\beta=\beta f_*$.

For the pair boundary the sign changes. Represent a relative $G''$-cycle by the projection of $kx$ with $x\in C_n(X;G)$. Since $k\partial x$ lies in the subspace chains, lift it there to $a\in C_{n-1}(A;G)$. Then $\partial x-a=hy$ for $y\in C_{n-1}(X;G')$. The relative class of $y$ is the Bockstein of the original class. Also $\partial a=hb$ for $b\in C_{n-2}(A;G')$, so $[b]$ is the Bockstein of the pair boundary. Differentiating $\partial x=a+hy$ gives $h(b+\partial y)=0$. Injectivity yields $\partial y=-b$. Therefore

```math
\partial_*\beta=-\beta\partial_*.
```

Thus the displayed square anticommutes and need not commute. For example, take $A$ obtained by attaching a disk to a circle by degree three, $X=CA$ its cone, and the coefficient sequence $0\to\mathbf Z\xrightarrow{3}\mathbf Z\to\mathbf Z/3\to0$. The cellular differential of $A$ is multiplication by three in degree two. Hence $H_2(A;\mathbf Z/3)\to H_1(A;\mathbf Z)$ by the Bockstein is an isomorphism of cyclic groups of order three. Pair boundaries for the cone are isomorphisms in the relevant degrees. The two routes from $H_3(X,A;\mathbf Z/3)$ are consequently opposite nonzero isomorphisms of order-three groups and are distinct.
