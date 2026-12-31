# Theorem 8.6

**Label:** Theorem 8.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s03-remarks.tex#L40-L98)

Write $\xi^n=\bigvee_{i=0}^{n-1}T^{-i}\xi$. Fix an invariant probability $\mu$ and a finite partition $\xi=\{A_1,\ldots,A_k\}$. By regularity choose compact $B_i\subset A_i$ such that the remainder $B_0$ has $\mu(B_0)\log k<1$. For the partition $\eta$ of these sets, $H_\mu(\xi\mid\eta)\leq\mu(B_0)\log k<1$. The sets $U_i=B_0\cup B_i$ form an open cover $\mathcal U$, since their complements are finite unions of compact sets. Each member of its $n$-fold join meets at most $2^n$ atoms of $\eta^n$, with at most two symbols possible at each time. A minimal subcover therefore gives $H_\mu(\eta^n)\leq\log N(\mathcal U^n)+n\log2$. Consequently $h_\mu(T,\xi)\leq h(T)+\log2+1$. Take the supremum over partitions and apply the same bound to $T^r$. The power formulas and division by $r\to\infty$ yield $h_\mu(T)\leq h(T)$.

For the reverse inequality fix $\varepsilon>0$. Let $\sigma_n$ be uniform on a largest $(n,\varepsilon)$-separated set of size $s_n$, and put $\mu_n=n^{-1}\sum_{i=0}^{n-1}T_*^i\sigma_n$. Along a subsequence realizing $\limsup n^{-1}\log s_n$ take a weak limit $\mu$ of $\mu_n$. It is invariant because $T_*\mu_n-\mu_n=(T_*^n\sigma_n-\sigma_n)/n$. Choose a $k$-atom partition $\xi$ by Lemma 8.5 with diameter less than $\varepsilon$ and $\mu$-null boundaries. Each atom of $\xi^n$ contains at most one selected point, so $H_{\sigma_n}(\xi^n)=\log s_n$.

For fixed $1<q<n$, decompose the time interval into length-$q$ blocks at each offset $0\leq j<q$. Subadditivity costs at most $2q\log k$ for each offset's leftover indices. Summing over offsets, each block start occurs once, whence

$$q\log s_n\leq\sum_{i=0}^{n-1}H_{T_*^i\sigma_n}(\xi^q)+2q^2\log k\leq nH_{\mu_n}(\xi^q)+2q^2\log k.$$

The last step uses concavity. All atoms of $\xi^q$ are continuity sets for $\mu$ by Remark (3), so their probabilities and entropies converge. Divide by $nq$, take the chosen limit and then let $q\to\infty$. The separated-set rate at $\varepsilon$ is at most $h_\mu(T,\xi)\leq\sup_\nu h_\nu(T)$. Let $\varepsilon\downarrow0$ to finish, including the infinite-entropy case.
