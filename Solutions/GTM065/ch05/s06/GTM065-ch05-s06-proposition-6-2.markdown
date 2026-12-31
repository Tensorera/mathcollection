# Proposition 6.2 — dimensions of primitive cohomology groups

**Label:** Proposition 6.2 — dimensions of primitive cohomology groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s06-the-hodge-riemann-bilinear-relations-on-a-kahler-manifold.tex#L108)

For $r\le n$, group all positive Lefschetz powers together in (6.1). This gives $H^r=P^r\oplus LH^{r-2}$. Indeed the decomposition of $H^{r-2}$ has exactly the primitive coefficients needed after increasing each exponent by one. Uniqueness implies that no nonzero element of $LH^{r-2}$ is primitive. Also $L$ is injective on $H^{r-2}$, because $Lu=0$ implies $L^{n-r+2}u=0$, and this last power is the hard Lefschetz isomorphism in degree $r-2$. Taking dimensions proves $b_0^r=b_r-b_{r-2}$ with $b_j=0$ for negative $j$.

For the basis argument in the source, a relation $\sum_{i,j}a_{ij}L^j\xi_i^{(j)}=0$ first forces $\sum_i a_{ij}\xi_i^{(j)}=0$ for each $j$ by primitive uniqueness, then all $a_{ij}=0$ by basis independence. Counting these independent positive-power vectors gives the telescoping sum $\sum_{j\ge1}(b_{r-2j}-b_{r-2j-2})=b_{r-2}$. This also shows the primitive dimensions are topological invariants in the stated range, even though their subspaces depend on $\omega$.
