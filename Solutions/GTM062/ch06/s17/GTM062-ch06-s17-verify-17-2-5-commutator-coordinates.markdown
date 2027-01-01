# 17.2.5. Theorem. (iii) Polynomial coordinates of the commutators.

**Label:** 17.2.5. Theorem. (iii) Polynomial coordinates of the commutators.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L110)

**Status:** Solved

Fix $i\ge2$. The central-series relation $[G_i,G]\le G_{i+1}$ gives $[a_1,a_i]\in G_{i+1}$, whence $a_i^{-1}a_1a_i=a_1[a_1,a_i]=a_1a_{i+1}^{c_{i,i+1}}\cdots a_s^{c_{is}}$ for fixed integers $c_{ij}$.

The group $L=\langle a_1,G_{i+1}\rangle$ has central series $L\ge G_{i+1}\ge\cdots\ge G_{s+1}=1$. Its first quotient is infinite cyclic, because a nonzero power of $a_1$ cannot belong even to $G_2$. The later factors are the original infinite cyclic factors. Thus $(a_1,a_{i+1},\ldots,a_s)$ is a Mal'cev basis of length $s-i+1<s$.

Apply the inductive powering formula in $L$ to the fixed element $a_i^{-1}a_1a_i$. Its $\eta$th power has first coordinate $\eta$ and remaining coordinates $\zeta_{ij}(\eta)$ polynomial over $\mathbf Q$ in $\eta$. Therefore

$$[a_1^\eta,a_i]=a_1^{-\eta}(a_i^{-1}a_1a_i)^\eta=\prod_{j=i+1}^s a_j^{\zeta_{ij}(\eta)}.$$

The earlier coordinates in the basis of $G_2$ are zero. This establishes the required polynomial dependence, including the empty tail for $i=s$.
