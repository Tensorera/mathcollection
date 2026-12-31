# 2.2.7. Examples. (IV).

**Label:** 2.2.7. Examples. (IV).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss02-generating-sets.tex#L165) · [Definition of the filtration](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss01-subgroups.tex#L95)

**Status:** Solved

Write $U=\mathbf{UT}_n(\mathbf Z)$ and $U_r=\mathbf{UT}_n^r(\mathbf Z)$. The entry $(xy)_{i,i+1}=x_{i,i+1}+y_{i,i+1}$ gives a surjective homomorphism to $\mathbf Z/p\mathbf Z$ by reduction modulo $p$, since $I+e_{i,i+1}$ maps to one. Its kernel $H_{ip}$ is maximal proper because the image has prime order. Intersecting these kernels over $i,p$ forces every first-superdiagonal entry to vanish. Thus $\Phi(U)\le U_2$.

For the reverse inclusion let $J_r$ be the additive group of strictly upper triangular matrices supported on diagonals $j-i\ge r$. Then $U_r=I+J_r$ and $J_rJ_s\subseteq J_{r+s}$ by the entry formula for products. Each $J_r$ is an ideal in the upper triangular matrix ring. Reduction modulo $J_{r+s}$ makes $I+X$ and $I+Y$ commute for $X\in J_r,Y\in J_s$, so $[U_r,U_s]\le U_{r+s}$. In particular $U_n=1$ and all $U_r$ are normal in $U$.

For any maximal proper subgroup $M$ choose the largest $r$ with $U_r\nsubseteq M$. Then $U_{r+1}\le M$. For $x\in U_r\setminus M$, commutators with $M$ lie in $U_{r+1}$, so $x$ normalizes $M$ (apply the same argument to $x^{-1}$). Maximality gives $U=\langle M,x\rangle$, hence $M$ is normal and $U/M$ is cyclic. Therefore $M$ contains every commutator.

For $j-i\ge2$ the commutator $aba^{-1}b^{-1}$ of $a=I+t e_{i,j-1}$ and $b=I+e_{j-1,j}$ equals $I+t e_{ij}$ by matrix multiplication. These transvections generate $U_2$. Indeed, working in increasing order of $j-i$, left multiplication by $I-x_{ij}e_{ij}$ clears the current entry $x_{ij}$ and changes only entries farther to its right in row $i$. Thus every member of $U_2$ reduces to $I$. Consequently every maximal proper $M$ contains $U_2$, giving equality. For $n=1$ the entire group is trivial and the equality holds directly.
