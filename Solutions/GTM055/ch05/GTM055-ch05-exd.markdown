# Chapter 5 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L61-L85) · [Riemann sums and Proposition 5.3](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L461-L474)

**Status:** Solved

**(i)** If all sufficiently fine tagged sums approach $J$, choose a mesh bound making every such sum within $\varepsilon/2$ of $J$. Any two then differ by less than $\varepsilon$. Conversely select tagged sums $S_n$ with mesh below $1/n$. The stated criterion makes them Cauchy in $\mathbb C$, hence convergent to some $J$. For any fixed sum $S$ with mesh below the criterion's $\delta$, comparison with sufficiently late $S_n$ and passage to the limit give $|S-J|\le\varepsilon$. Applying this with half any desired tolerance proves convergence of all tagged sums to $J$ and the requested non-strict estimate. The $x$ under the integral at line 64 should denote the given arc $\alpha$.

**(ii)** Let $L=L(\alpha)$. Refine a partition of mesh below $\delta$ and form an arbitrary sum for $f$ on the refinement. In each old interval the increment of $\alpha$ is the sum of its refined increments. Expressing the old sum accordingly, its difference from the refined sum is bounded by the sum of the refined increment moduli times the differences of the corresponding function values. Each difference is less than $\varepsilon$, since the tags come from one old interval. The total is at most $L\varepsilon$, strictly less if $L>0$.

Use the common refinement of the two given partitions and a single tagged sum for $f$ on it. The preceding comparison costs at most $L\varepsilon$ for each original partition when both use $f$. Replacing the second original sum's values by those of $\tilde f$ costs at most $L\eta$. Thus $|S-S'|\le L(2\varepsilon+\eta)$, strictly for $L>0$. The strict inequality at line 69 cannot hold for a constant arc, where both sides vanish. The non-strict version holds in every case.

For continuous $f$, uniform continuity of $f\circ\alpha$ on the compact parameter interval supplies $\delta$ for arbitrarily small $\varepsilon$. Taking $\tilde f=f$ gives the Cauchy criterion and hence Proposition 5.3. Holding either specified sum fixed and taking the other sums for $f$ to the integral gives respectively the bounds $2L\varepsilon$ and $L(2\varepsilon+\eta)$.

**(iii)** The constant-arc case is immediate. Otherwise choose a bounded open $U$ containing the compact range $W$ with $\overline U\subseteq\Delta$, using finitely many small disks with closures in $\Delta$. Let $d=\operatorname{dist}(W,\mathbb C\setminus U)>0$. Choose $q>0$ with $3Lq<\varepsilon$. Uniform continuity of $f$ on $\overline U$ supplies $r\in(0,d)$ such that distances below $r$ give changes below $q$. Uniform continuity of $\alpha$ supplies $\delta$ making every subarc of parameter length below $\delta$ have diameter below $r$.

Each chord of such a partition lies in the $r$-ball about its starting point, hence in $U$. Let $S$ be the original arc sum tagged at the starting points. By (ii) the original integral differs from $S$ by at most $2Lq$. On each chord subtract the constant value of $f$ at its starting point. The integral of this difference is bounded by $q$ times the chord length, by the line integral estimate. The constant contributions sum to $S$, and the sum of chord lengths is at most $L$. Thus the polygonal integral differs from $S$ by at most $Lq$, proving the required strict bound. Zero-length consecutive edges may be omitted. A wholly constant polygon has zero integral and can, if a regular approximation is required, be replaced by a sufficiently short segment traversed in both directions within the domain.
