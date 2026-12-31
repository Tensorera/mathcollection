# Chapter V, §4 — quadratic construction of geodesic holomorphic coordinates

**Label:** Chapter V, §4 — quadratic construction of geodesic holomorphic coordinates

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s04-differential-operators-on-a-kahler-manifold.tex#L330)

Assume $h(0)=I$ in the old coordinates $z$. Put $C^k_{ab}=\partial_a h_{bk}(0)$, symmetric in $a,b$ by (4.7). Specify the old coordinates in terms of the new coordinates $w$ by $z_k=w_k-\tfrac12\sum_{a,b}C^k_{ab}w_aw_b$. The derivative is the identity at zero, so the holomorphic inverse function theorem applies. In the new chart $h'_{ij}=\sum_{k,l}h_{kl}(z(w))\partial_i z_k\overline{\partial_jz_l}$. At zero its holomorphic derivative is $\partial_a h'_{ij}(0)=\partial_a h_{ij}(0)-C^j_{ai}=0$. Hermitian symmetry gives the conjugate derivative vanishing as well. Thus $h'(w)=I+O(|w|^2)$.

The sign at line 336 corresponds to the map from new coordinates to old coordinates. If line 332 is read as writing the new coordinates in terms of the old, the quadratic coefficient must instead be $+C^k_{ab}$, by inversion to second order. At the center the first derivatives of the star and of $L,\Lambda$ now vanish, reducing the first-order commutators of Theorem 4.8 to their Euclidean values.
