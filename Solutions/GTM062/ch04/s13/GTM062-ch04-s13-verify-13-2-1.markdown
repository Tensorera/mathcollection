# 13.2.1. Theorem.

**Label:** 13.2.1. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss02-representations-by-permutations-of-cosets.tex#L16)

**Status:** Solved

If $Hx=Hy$, then $Hxg=Hyg$, so $\pi_g(Hx)=Hxg$ is well-defined. Its inverse is $\pi_{g^{-1}}$, and applying $\pi_g$ then $\pi_h$ sends $Hx$ to $Hxgh$. Thus $g\mapsto\pi_g$ is a homomorphism in right-action notation.

An element $g$ fixes every coset precisely when $xgx^{-1}\in H$ for all $x$. Equivalently,

$$g\in\bigcap_{x\in G}x^{-1}Hx.$$

The source's displayed equality of an element with this intersection should be membership. The intersection is normal because conjugation permutes its factors, and it lies in $H$ by taking $x=1$. Every normal subgroup $N\le H$ satisfies $N=x^{-1}Nx\le x^{-1}Hx$ for every $x$, so it lies in the intersection. This identifies the kernel with the core.
