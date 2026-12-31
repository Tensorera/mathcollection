# 14.2.2. Theorem.

**Label:** 14.2.2. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss02-a-matrix-representation.tex#L48)

**Status:** Solved

A nonidentity reduced word involves a finite subset $Y\subseteq X$. Killing generators outside $Y$ gives a retraction onto $F(Y)$ that preserves this word. Hence these retractions have trivial common kernel, and it suffices to separate elements of finite-rank free groups.

By Exercise 14.1.11 and Theorem 14.2.1 with $n=p$, each such group embeds in $\langle t_{12}(p),t_{21}(p)\rangle\le\Gamma_2(p)$. Put $D_j=\Gamma_2(p^j)$. Reduction modulo $p^j$ is a homomorphism into a finite group with kernel $D_j$, so these are normal finite-index subgroups. Their intersection is trivial because an integer divisible by every power of $p$ is zero.

For $j\ge1$ the map $I+p^jA\mapsto A\bmod p$ from $D_j$ to the additive group of two by two matrices over $\mathbf F_p$ is a homomorphism with kernel $D_{j+1}$. Indeed the cross term in multiplication is divisible by $p^{2j}$ and hence by $p^{j+1}$. Thus each $D_j/D_{j+1}$ is a finite elementary abelian $p$-group. Multiplication of indices proves $D_1/D_k$ is a finite $p$-group.

For the [binomial computations](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss02-a-matrix-representation.tex#L54), the matrix $A$ may be any integral matrix, a needed extension of the source's restriction to determinant one. The first nonconstant term of $(I+p^j A)^p$ is divisible by $p^{j+1}$ and every higher term by $p^{2j}$, proving the congruences even for $p=2$.

Choose $k$ for which the given nonidentity matrix is outside $D_k$. Composing the retraction, embedding and quotient separates the original word in a finite $p$-group, or in the image subgroup if a surjection is required.
