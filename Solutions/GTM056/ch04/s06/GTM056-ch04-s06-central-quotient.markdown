# §6, Free product description of G/N

**Label:** §6, Free product description of G/N

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s06-application-to-knot-theory.tex#L164) · [Presentation](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s06-application-to-knot-theory.tex#L152)

**Status:** Solved

Let $G=\langle\alpha,\beta\mid\alpha^m\beta^n\rangle$ and $z=\alpha^m=\beta^{-n}$. Since $z$ is a power of each generator, it commutes with both and hence is central. Thus $N=\langle z\rangle$ is normal. Killing $z$ imposes $\alpha^m=1$ and, by the original relation, $\beta^n=1$. Conversely these two relations imply the original relator and kill $z$.

Consequently $G/N$ has presentation $\langle a,b\mid a^m,b^n\rangle$. A homomorphism out of this group to any $H$ is exactly a choice of elements $u,v\in H$ with $u^m=v^n=1$. Such choices are precisely pairs of homomorphisms $C_m\to H$ and $C_n\to H$. This verifies the free-product universal property and proves $G/N\cong C_m*C_n$.

Here $m,n>1$, so this free product has trivial center by Exercise III.4.1. The image of $Z(G)$ under the surjection to $G/N$ is central, whence $Z(G)\subseteq N$. The reverse inclusion was proved above, so $N=Z(G)$.
