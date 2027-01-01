# Remark after Theorem 5.2 — elliptic complexes of different positive orders

**Label:** Remark after Theorem 5.2 — elliptic complexes of different positive orders

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L157)

Suppose the consecutive differentials have positive integer orders $k_j$ and their principal symbol sequence is exact. Choose a common multiple $M$ of the $k_j$ and put $a_j=M/k_j$. Define $\Delta_j=(L_j^*L_j)^{a_j}+(L_{j-1}L_{j-1}^*)^{a_{j-1}}$, omitting absent endpoint terms. Both summands now have order at most $2M$. On the symbol decomposition $E_{j,x}=\operatorname{im}A\oplus^\perp\operatorname{im}B^*$ the two positive matrices $AA^*,B^*B$ are separately invertible on their corresponding summands and vanish on the others. Their positive powers have the same properties. Hence $\Delta_j$ is elliptic and self-adjoint.

For any positive operator of the form $T^*T$ on smooth sections, $\ker(T^*T)^a=\ker T$. Indeed its quadratic form is $\|(T^*T)^{a/2}u\|^2$ for even $a$ or $\|T(T^*T)^{(a-1)/2}u\|^2$ for odd $a$. Successive use of the energy identity reduces a vanishing power to $Tu=0$. Thus the modified harmonic space remains $\ker L_j\cap\ker L_{j-1}^*$.

The Green decomposition for $\Delta_j$ gives an orthogonal sum of harmonics and terms in the images of $L_{j-1}$ and $L_j^*$. These images are orthogonal by the complex identity, so harmonic representatives again give cohomology. Finally $L_j\Delta_j=\Delta_{j+1}L_j$ follows from $L_j(L_j^*L_j)^a=(L_jL_j^*)^aL_j$ and vanishing of the neighboring products. Uniqueness on harmonic complements yields Green commutation. This gives the stated modification for positive differential orders.
