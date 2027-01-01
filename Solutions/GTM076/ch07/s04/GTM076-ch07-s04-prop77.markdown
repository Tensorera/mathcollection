# Proposition 7.7

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch07-s04-ample-sheaves.tex#L16)

**Label:** Proposition 7.7

**Status:** Solved

Write $\Xi=\{s_1,\ldots,s_l\}$ and $i=\Phi_\Xi$. Generation gives $X=\bigcup X_{s_j}$. On $X_{s_j}$ the universal projective frame $T_j$ pulls back to $s_j$, so the local trivializations identify $i^*\mathcal O(1)$ with $\mathcal L$.

Let $A_\Xi$ be the image of the graded homomorphism $R[T_1,\ldots,T_l]\to\bigoplus_{m\ge0}\Gamma(X,\mathcal L^m)$ given by these sections. On chart $j$ the map $(A_\Xi)_{[s_j]}\to\Gamma(X_{s_j},\mathcal O_X)$ is surjective because $i$ is a closed immersion and the chart coordinate ratios generate the quotient ring. It is injective because a homogeneous section vanishing on $X_{s_j}$ is killed by a power of $s_j$ by Lemma 7.2(i), applied to its invertible sheaf. Thus the local maps identify $X$ with $\operatorname{Proj}A_\Xi$, and the frame description gives $\mathcal L\cong\widetilde{A_\Xi(1)}$. This proves very ampleness. If the base ring acts with a kernel, one may equivalently use the homogeneous defining ideal of the given projective closed immersion, retaining the original degree-zero ring by omitting its degree-zero part.

Now enlarge the set by $t_1,\ldots,t_b$. Projection onto the first $l$ homogeneous coordinates is defined on the open $P'$ where at least one of them is nonzero. The new map $j=\Phi_\Sigma$ lands there and projects to $i$. Over each old chart the new coordinates are the ratios $t_a/s_j$, so the new map is the graph of regular functions on the old closed subscheme. It is a closed immersion into $P'$ by these affine descriptions. Moreover $X$ is proper over $R$ by its original projective embedding, and the enlarged projective space is separated over $R$. Thus $j$ is proper, with closed image in the whole projective space. A locally closed immersion with closed image is a closed immersion, as can also be checked on $P'$ and the open complement of its image. The old sections still generate, so $X_\Sigma=X$.
