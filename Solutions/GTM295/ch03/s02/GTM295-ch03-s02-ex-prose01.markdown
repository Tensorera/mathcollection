# GTM295 · Finite box covers

- **Statement:** [Unnumbered exercise, line 58](../../../../ConvertedLatex%28EN%29/GTM295/chapters/ch03-s01-extension-in-higher-dimension.tex#L58)
- **Status:** Solved

For a nonempty box $Q$ let $N_h(Q)$ count closed grid cubes of side $h=2^{-n}$ meeting it. In coordinate $j$ the number of grid intervals meeting the corresponding interval differs from $(b_j-a_j)/h$ by at most two, since only endpoint cells affect the count. Multiplying coordinate counts shows $h^dN_h(Q)\to\prod_j(b_j-a_j)$, including zero side lengths. Empty boxes contribute zero. Every grid cube meeting $P$ contains a point of $P$ and therefore meets some covering box. Hence $N_h(P)\le\sum_iN_h(P_i)$. Multiply by $h^d$ and take limits through the finite sum to get the volume inequality.
