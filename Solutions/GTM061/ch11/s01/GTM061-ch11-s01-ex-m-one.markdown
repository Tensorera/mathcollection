# Chapter XI, §1, the case m = 1 < n

**Label:** Chapter XI, §1, the case m = 1 < n

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch11-s01-homotopy-operations.tex#L154)

**Status:** Solved

Let $G=\pi_1X$, $A=\pi_nY$, and $I_G=\ker(\mathbb Z[G]\to\mathbb Z)$ the augmentation ideal. Use connected CW models. Since $Y$ is simply connected, the universal cover of $X\vee Y$ is obtained from $\widetilde X$ by attaching a copy $Y_g$ of $Y$ at each lift of the wedge point, indexed by $g\in G$. Up to homotopy this is $\widetilde X\vee\bigvee_gY_g$, by contracting a tree joining the chosen vertices.

The summands are simply connected, and each $Y_g$ is $(n-1)$-connected. The first mixed terms between $\widetilde X$ and $Y_g$ occur only in degree $n+1$, and those between different $Y_g$ in degree $2n-1>n$. The same conclusion for infinitely many summands follows from compactness of sphere representatives in a CW wedge. Hence through degree $n-1$ the wedge-to-product map gives isomorphisms, and in degree $n$ it is
$$\pi_nX\oplus(\mathbb Z[G]\otimes A)\longrightarrow\pi_nX\oplus A,\qquad (x,v)\mapsto(x,(\epsilon\otimes1)v).$$
The kernel is $I_G\otimes A$, since augmentation is split as a homomorphism of abelian groups. The homotopy sequence of the product pair identifies this with $\pi_{n+1}(X\times Y,X\vee Y)$ and gives vanishing below that degree.

The generator $(g-1)\otimes a$ corresponds to $[j_{1*}g,j_{2*}a]$ by the fundamental-group action formula. Thus $I_G$ replaces the naive tensor factor $\pi_1X$ in this case.
