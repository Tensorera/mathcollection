# Theorem 9.10

**Label:** Theorem 9.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s03-the-variational-principle.tex#L40-L180)

Write $\xi^n=\bigvee_{j=0}^{n-1}T^{-j}\xi$. We prove both inequalities.

(1) Fix an invariant probability $\mu$, a finite partition $\xi=\{A_1,\ldots,A_k\}$ and $a>0$. Choose disjoint compact cores $K_i\subset A_i$ such that the remainder $K_0$ satisfies $\mu(K_0)\log k<a$. The partition $\eta$ into these cores and the remainder has $H_\mu(\xi\mid\eta)<a$. Choose $r>0$ so small that a closed radius-$r$ ball meets at most one nonempty core with positive index, and $d(x,y)\leq r$ gives $|f(x)-f(y)|<a$.

Let $E$ be a maximal $(n,r)$-separated set, hence spanning. For each nonempty atom $C$ of $\eta^n$ choose a point of its closure maximizing $S_nf$, and assign it a center $y(C)\in E$ within orbit distance $r$. At each observation time a fixed center can meet closures of at most two partition atoms, the remainder and at most one compact core. Thus there are at most $2^n$ atoms assigned to each center. With $b_C=\sup_C S_nf$ we obtain

$$\sum_Ce^{b_C}\leq 2^ne^{na}\sum_{y\in E}e^{S_nf(y)}\leq2^ne^{na}P_n(T,f,r).$$

By Lemma 9.9, $H_\mu(\eta^n)+n\int f\,d\mu\leq\log\sum_Ce^{b_C}$. Divide by $n$, take limits and use the conditional entropy bound to get $h_\mu(T,\xi)+\int f\,d\mu\leq P(T,f)+\log2+2a$. Taking the partition supremum and letting $a\downarrow0$ leaves a universal additive $\log2$. Apply this inequality to $T^l,S_lf$ and the same invariant measure. The entropy and pressure power formulas and invariance multiply the desired quantities by $l$. Dividing by $l$ and letting $l\to\infty$ removes the constant.

(2) Fix $\varepsilon>0$. Choose separated sets $E_n$ with weights $Z_n=\sum_{x\in E_n}e^{S_nf(x)}\geq P_n(T,f,\varepsilon)/2$. Let $\sigma_n$ give mass $e^{S_nf(x)}/Z_n$ to $x\in E_n$, and let $\mu_n=n^{-1}\sum_{j=0}^{n-1}T_*^j\sigma_n$. Along a subsequence realizing the separated upper rate take a weak limit $\mu$ of $\mu_n$. Telescoping against continuous functions proves invariance. Choose a partition $\xi$ of $k$ atoms of diameter less than $\varepsilon$ with $\mu$-null boundaries by Lemma 8.5. Every $n$-name atom contains at most one selected point, so

$$\log Z_n=H_{\sigma_n}(\xi^n)+n\int f\,d\mu_n.$$

For $1\leq q<n$, decompose the observation interval into length-$q$ blocks at each of the $q$ offsets. Each offset has fewer than $2q$ leftover observations. Entropy subadditivity, the fact that each block start occurs at most once in the combined sum, and concavity in the measure give

$$qH_{\sigma_n}(\xi^n)\leq\sum_{i=0}^{n-1}H_{T_*^i\sigma_n}(\xi^q)+2q^2\log k\leq nH_{\mu_n}(\xi^q)+2q^2\log k.$$

Every atom of $\xi^q$ is a continuity set for $\mu$, since its boundary lies in a finite union of pullbacks of null boundaries. Divide the estimates by $nq$ and take the chosen subsequence. This gives $P(T,f,\varepsilon)\leq q^{-1}H_\mu(\xi^q)+\int f\,d\mu$. Now $q\to\infty$ gives an upper bound $h_\mu(T)+\int f\,d\mu$. Taking the supremum over invariant measures and then letting $\varepsilon\downarrow0$ proves the other inequality by Theorem 9.1.
