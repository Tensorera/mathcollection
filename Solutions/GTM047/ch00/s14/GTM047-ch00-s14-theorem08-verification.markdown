# Theorem 14.8 — verification

**Label:** Theorem 14.8 — verification

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Theorem 14.8](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L157) · [Outlined proof](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L18)

**Status:** Solved

The statement is correct for a connected complex, as suggested by the standing path-connected setting at the start of the section. The phrase every complex at line 157 needs that qualification for surjectivity. For a disjoint union of two polygonal circles with base point on the first, the image in $H_1(K)=\mathbb Z\oplus\mathbb Z$ is just the first summand.

For a connected complex choose an edge path $b_v$ from $P_0$ to every vertex $v$. For each oriented edge $e=[u,v]$ define the based loop $p_e=b_u e b_v^{-1}$. For any integral simplicial cycle $z=\sum_e n_e e$, the loop product $\prod_e p_e^{n_e}$ is finite and has chain $z$. Indeed the extra chains $Z(b_u)-Z(b_v)$ cancel after summation because the coefficient at every vertex in $\partial z$ is zero. Here $Z$ counts signed edges on open paths too. Thus $h$ is onto.

For the kernel, write $G=\pi(|K|,P_0)$ and $G_{\rm ab}=G/[G,G]$. Define a homomorphism from the free abelian edge-chain group to $G_{\rm ab}$ by sending an oriented edge to the class of $p_e$ and its reverse to the negative class, writing the abelian group additively. The boundary of each oriented triangle maps to zero, because multiplying the three corresponding loops cancels the intervening backtracks, leaving a conjugate of a triangle boundary, which contracts in the filled triangle. The map therefore induces $j:H_1(K)\to G_{\rm ab}$ on cycles modulo boundaries.

The map $h$ factors through $G_{\rm ab}$ since its target is abelian. For an edge loop the product of its successive $p_e$ is homotopic to that loop, after canceling consecutive return paths and choosing $b_{P_0}$ constant. Thus $j$ composed with the factored $h$ is the identity on $G_{\rm ab}$. Conversely the signed-chain cancellation for cycles gives the identity on $H_1(K)$. This proves $\ker h=[G,G]$ without the false coefficient assertion of Problem 14.10. For disconnected $K$ the same kernel conclusion holds by restricting to the base component, whose homology injects into the direct sum over all components.
