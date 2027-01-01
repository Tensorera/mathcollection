# 16.7.2 (compact multipliers and approximation by polynomial kernels)

**Label:** 16.7.2 (compact multipliers and approximation by polynomial kernels)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L34)

On the circle a multiplier $U:L^p\to L^q$ is compact if and only if it is a norm limit of convolutions by trigonometric polynomials. One direction follows because these convolutions have finite rank.

For $q<\infty$, the Fejér operators $F_N*$ are contractions tending strongly to the identity on $L^q$. A finite-net argument makes this convergence uniform on the compact closure of the image of the unit ball under $U$. Hence $\|F_N*U-U\|_{p,q}\to0$, and $F_N*U$ has a polynomial kernel.

For $q=\infty$ and $p<\infty$, every output has a continuous representative by polynomial approximation of the input and uniform convergence of polynomial outputs. The same compact-set argument works in $C$, whose norm agrees with the essential supremum there. For $p=q=\infty$, write $U=\mu*$ by the endpoint representation. Its restriction to $C$ is compact in $C$, since that subspace is closed in $L^\infty$. Fejér approximation therefore converges in operator norm on $C$. The convolution norms on both $C$ and $L^\infty$ equal the measure variation norm, so the same approximation converges on $L^\infty$.
