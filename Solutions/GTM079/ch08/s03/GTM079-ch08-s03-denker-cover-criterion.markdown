# §8.3 Denker’s criterion

**Label:** §8.3 Denker’s criterion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L18)

Read the sequence as $\{\alpha_n\}_{n\geq1}$ and the sum as an infinite series. Here is the sufficiency direction. Put $\mathcal U_k=\bigvee_{i=1}^k\alpha_i$ and $b_i=h(T,\alpha_i)$. Cover subadditivity gives $h(T,\mathcal U_k)\leq\sum_i b_i$, so the assumed limit $H=h(T)$ is finite.

Write $\mathcal V^m=\bigvee_{j=0}^{m-1}T^{-j}\mathcal V$. For fixed $n$ and large $m$ there is a probability $\sigma_m$ assigning every member of $\mathcal U_n^m$ mass at most
$$
(2+m|\mathcal U_n|\log 2)/N(\mathcal U_n^m),
$$
where $N$ is the minimum subcover size. Indeed take one representative per **full membership pattern** at each orbit segment, so there are at most $2^{m|\mathcal U_n|}$ representatives and covering them covers $X$. If every nonempty subset has some cover member taking at least a fraction $p$ of it, greedy removal covers all representatives in at most $1+\log(2^{m|\mathcal U_n|})/p$ steps (round down the quotient and add one). Taking $p$ the minimum over subsets of the largest such fraction gives the claimed bound for uniform measure on a minimizing subset.

Let $\nu_n$ be a subsequential limit of $m^{-1}\sum_{j<m}T_*^j\sigma_m$ (sums start at zero). It is invariant by telescoping. For $k\le n$ each member of $\mathcal U_k^m$ is covered by at most $\prod_{i=k+1}^n N(\alpha_i^m)$ members of $\mathcal U_n^m$. Thus for any finite partition $P$ refining $\mathcal U_k$,
$$
\liminf_m m^{-1}H_{\sigma_m}(P^m)
\ge h(T,\mathcal U_n)-\sum_{i>k} b_i
$$
by the negative logarithm of the largest atom mass. For fixed $r$, split the name into $r$-blocks with each of the $r$ possible initial offsets, bounding the two ends by $2r\log|P|$. Averaging and using concavity gives
$$
m^{-1}H_{\sigma_m}(P^m)\le r^{-1}H_{m^{-1}\sum_{j<m}T_*^j\sigma_m}(P^r)+2r\log|P|/m.
$$
Take a subsequential limit $\nu$ of $\nu_n$ as $n\to\infty$. For each fixed $k$ choose $P$ refining $\mathcal U_k$ with boundaries null for all these measures, by disjointifying a finite subcover of subordinate balls avoiding the countably many exceptional radii at each center. Invariance ensures the same for $P^r$. Passing first in $m$, then in $n$, and finally in $r$ gives $h_\nu(T)\ge h_\nu(T,P)\ge H-\sum_{i>k}b_i$. Let $k\to\infty$ and apply Theorem 8.6.

**Necessity.** For $H=0$ use trivial covers. Assume now $0<H<\infty$ and choose an ergodic maximizer $\mu$ by Theorem 8.7(iii). It is nonatomic since an ergodic law with an atom is supported on a finite cycle by recurrence. Choose increasing finite partitions $P_i$ with rates $h_i>H-2^{-i}$ by taking successive joins, starting with trivial $P_0$ and $h_0=0$. Put $\epsilon_i=2^{-i}$ for $i\ge1$, $\epsilon_0=0$, and $\mathcal U_0=\{X\}$.

We maintain the following property. For every sufficiently large $m$ there is a set of measure tending to one as $m\to\infty$ on which each member of $\mathcal U_i^m$ meets at most $\exp(m\epsilon_i)$ different $P_i^m$ atoms. This holds at zero. It implies $h(T,\mathcal U_i)\ge h_i-\epsilon_i$, since by Shannon–McMillan–Breiman (§4.5) one may further discard a set of vanishing measure so each remaining atom has mass at most $\exp(-m(h_i-\eta))$ for any $\eta>0$. Count the atoms needed to cover the remaining mass and let $\eta\downarrow0$.

Fix step $i$, put $P=P_i$, $\epsilon=\epsilon_i$ and $R=\epsilon_{i-1}+h_i-h_{i-1}+3\epsilon$. For all sufficiently large block lengths $n$ there is a good set $G$ of measure arbitrarily close to one where each member of $\mathcal U_{i-1}^n$ meets at most $e^{n(R-\epsilon)}$ different $P^n$ atoms. Indeed intersect the preceding good set with the typical sets where the old partition atom has mass at most $e^{-n(h_{i-1}-\epsilon)}$ and the new one at least $e^{-n(h_i+\epsilon)}$. Divide these bounds within each old atom.

Color the $P^n$ atoms with $B=\lceil e^{nR}\rceil$ colors so that within each such list every color occurs fewer than $n$ times. Independent uniform colors work with positive probability since the probability of any violation is at most
$$
|\mathcal U_{i-1}|^n B (e^{n(R-\epsilon)}/B)^n<1
$$
by counting subsets of size $n$. We will record a color only at starts of disjoint good blocks.

Here are the details ensuring almost full coverage even for noninvertible $T$. Fix $0<\delta<1/4$ with $2\delta\log|P|<\epsilon/3$, and take $n$ sufficiently large that $\mu(G^c)<\delta/4$. Let $D(x)$ be the first future hit time (including zero) of a Borel set of positive measure less than $\delta/(8n)$, finite almost surely by ergodicity. For each residue $r$ modulo $n$ mark starts where $n\le D<\infty$, $D\equiv r\pmod n$ and $x\in G$. Marks for a fixed residue are spaced at least $n$ apart since $D$ counts down. For some residue the marked set $S$ has $n\mu(S)>1-\delta/2$ by summing over residues and using the union bound for $D<n$.

Label points in $S$ by their block color (numbered from $1$ to $B$) and all others by zero. Take disjoint compact cores of these $B+1$ Borel classes losing total mass less than $\rho$, where $0<2\rho<1/2$ and
$$
H_2(2\rho)+2\rho\log(B+1)<\epsilon/3
$$
with $H_2$ binary entropy. For each label take the open complement of all **other** cores. These sets form $\alpha_i$. True labels always give a covering name, and on cores the name is forced. By spacing, a length-$m$ true name has at most $m/n+1$ nonzeros. Counting positions and colors gives
$$
h(T,\alpha_i)\le H_2(1/n)+n^{-1}\log B\le R+2\epsilon
$$
for sufficiently large $n$, using $\binom mj\le e^{mH_2(j/m)}$. These bounds are summable by telescoping the rates.

Finally by the ergodic theorem on a set of measure tending to one, fewer than $2\rho m$ positions miss the cores and the complete marked blocks in the name cover at least $(1-2\delta)m$ positions (the last $n$ positions cost only a bounded error). Fix a member of $\mathcal U_i^m$ and a representing sequence of cover choices. Its new cover choices allow at most $\exp(m(\epsilon/3+o(1)))$ true label strings by the same binomial estimate. Each such string specifies the complete marked blocks and their colors. The old cover choices on each block and the coloring give at most $n$ possible partition words there. The remaining positions are arbitrary. Thus the total list size is at most
$$
\exp(m(\epsilon/3+o(1)))\,n^{m/n}|P|^{2\delta m}\le e^{m\epsilon},
$$
having chosen $n$ also with $(\log n)/n<\epsilon/3$. This proves the induction and both required cover conditions.
