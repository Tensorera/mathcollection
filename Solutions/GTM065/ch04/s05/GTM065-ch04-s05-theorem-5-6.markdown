# Theorem 5.6 — Euler characteristic and Hodge numbers

**Label:** Theorem 5.6 — Euler characteristic and Hodge numbers

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L216)

Filter the complexified de Rham complex by holomorphic degree, $F^p\mathcal E^r=\bigoplus_{a\ge p}\mathcal E^{a,r-a}$. The decomposition $d=\partial+\bar\partial$ preserves this filtration. Its associated graded differential is $\bar\partial$, so the first page of the bounded Fröhlicher spectral sequence is $E_1^{p,q}=H^q(X,\Omega^p)$. These groups are finite dimensional by Example 5.5 and vanish outside the square $0\le p,q\le n$.

On page $s$, the differential has bidegree $(s,1-s)$, hence raises total degree by one. Group the page into finite-dimensional spaces $C_s^r=\bigoplus_{p+q=r}E_s^{p,q}$. The next page is their cohomology. If $B_s^r$ denotes the image entering degree $r$, rank-nullity gives $\dim C_s^r=\dim C_{s+1}^r+\dim B_s^r+\dim B_s^{r+1}$. Alternating summation cancels the boundary dimensions, proving that the Euler characteristic is unchanged from one page to the next.

The finite filtration guarantees convergence to the associated graded spaces of $H^r(X,\mathbf C)$. Their dimensions sum to $b_r(X)$ in each total degree. Thus the alternating total dimension on the stable page is $\sum_r(-1)^rb_r(X)$, while on the first page it is $\sum_{p,q}(-1)^{p+q}h^{p,q}(X)$. Equality proves the theorem without requiring degeneration at the first page.
