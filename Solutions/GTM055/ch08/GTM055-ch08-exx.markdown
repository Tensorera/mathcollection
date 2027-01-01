# Chapter 8 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L275-L287)

**Status:** Solved

Set $M=\sup|\varphi|$, $V=L(b)$ and $J=\int_a^b\varphi\,d\alpha$. For a partition $P$ with intervals $I_i=[u_i,v_i]$ write $z_i=\alpha(v_i)-\alpha(u_i)$ and $o_i=\sup_{s,t\in I_i}|\varphi(s)-\varphi(t)|$. We first show $\sum_i o_i|z_i|\to0$ with the mesh. Given $\varepsilon>0$, L(i) makes every difference of two tagged sums on a sufficiently fine partition smaller than $\varepsilon$. For arbitrary pairs of tags put $w_i=(\varphi(s_i)-\varphi(t_i))z_i$. Every subset sum of the $w_i$ has modulus below $\varepsilon$, by using identical tags elsewhere. Grouping the positive and negative real parts separately gives $\sum_i|\Re w_i|\le2\varepsilon$, and likewise for the imaginary parts. Thus $\sum_i|w_i|\le4\varepsilon$. Approaching the finitely many oscillation suprema gives the claim.

Choose such a fine partition refining a partition whose length sum exceeds $V-\varepsilon$. Refinement cannot decrease that sum. With $V_i=V(\alpha;u_i,v_i)$ we obtain $\sum_i o_iV_i\le4\varepsilon+2M\varepsilon$, since $\sum_i(V_i-|z_i|)<\varepsilon$.

On each $I_i$ form the complex measure $\eta_i$ for the restriction of $\alpha$ to that interval by constant extension, and the positive measure $\rho_i$ for the restriction of $L$. As in K, the interior restrictions agree with the original ones and the two endpoint contributions at each cut add to the full jump. Hence $\sum_i\eta_i=\zeta_\alpha$, $\sum_i\rho_i=\mu_L$, with total masses $z_i,V_i$ respectively. Moreover $|\eta_i|\le\rho_i$. To see this without assuming right continuity, normalize $\alpha$ at interior points of $I_i$ by taking right limits, retaining the endpoints. This leaves $\eta_i$ unchanged. Normalize $L$ in the same way. For any two ordered nodes the modulus of the normalized increment of $\alpha$ is bounded by the normalized increment of $L$, by passing to right limits in the original inequality, keeping endpoints fixed. Thus the normalized length function has increments bounded by those of normalized $L$. Problem W(ii) and positivity of the measure for their increasing difference give the domination.

For arbitrary tags $\tau_i$ it follows that $|\int\varphi\,d\zeta_\alpha-\sum_i\varphi(\tau_i)z_i|\le\sum_i\int|\varphi-\varphi(\tau_i)|\,d\rho_i\le\sum_i o_iV_i$. Choose the meshes also small enough that the sum differs from $J$ by less than $\varepsilon$. Letting $\varepsilon\downarrow0$ proves equality. Applying the same domination on $[a,b]$ yields $|J|\le\int|\varphi|\,d\mu_L\le L(b)M$. The printed maximum must be a supremum unless attained. For example $\varphi(t)=t$ for $0\le t<1$ and $\varphi(1)=0$ is Riemann integrable against $\alpha(t)=t$ but has no maximum.
