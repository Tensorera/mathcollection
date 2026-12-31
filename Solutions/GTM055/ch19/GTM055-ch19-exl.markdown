# Chapter 19 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L182-L216)

**Status:** Solved

**(i)** The closed span $M$ is weakly closed by Hahn–Banach. All partial sums belong to $M$, so their weak limit $x$ belongs to $M$. Consequently $\sum_n f_p(x_n)=f_p(x)\to f_0(x)=\sum_n f_0(x_n)$.

**(ii)** For each $f\in E^*$ every subseries of $\sum_n f(x_n)$ converges by hypothesis. Problems F(ii) and D give $\sum_n|f(x_n)|<\infty$. This is weak summability of the indexed family.

**(iii)** Set $Tf=(f(x_n))_n$, bounded by J. Every weak subseries sum $x_J$ lies in $M$ by the argument of (i), with the ordinary finite sum used for finite $J$. Thus $F_J(Tf_p)=f_p(x_J)\to f_0(x_J)=F_J(Tf_0)$, proving (8). Finite linear combinations of indicators are uniformly dense in $\ell_\infty$ by approximating the bounded range of a sequence by finitely many values. Since $\sup_p\|Tf_p-Tf_0\|_1\le\|T\|(1+\|f_0\|)$, approximation gives convergence against every member of $\ell_\infty$. Hence $Tf_p\rightharpoonup Tf_0$ in $\ell_1$, and the Schur property (Problem 15D) gives norm convergence. The hint's reference to weak convergence of $f_p$ itself should refer to $Tf_p$.

**(iv)** The countably generated closed span $M$ is separable. Restrict the given sequence to $M$ and take a diagonal subsequence converging on a countable dense subset. The common norm bound one extends pointwise convergence to every vector in $M$ and makes the limit a linear functional of norm at most one. Hahn–Banach extends it to $f_0\in B_{E^*}$. Part (iii) gives $Tf_{p_k}\to Tf_0$ in norm. For a sequence in the closure of $T(B_{E^*})$, approximate its $k$th term by an image point within $1/k$ and apply the preceding argument. The closure is sequentially compact and hence compact in this metric space. Thus $T$ is compact.

**(v)** Let $P_k$ retain precisely coordinates $n\ge k$. These contractions converge pointwise to zero on $\ell_1$. On the compact closure of $T(B_{E^*})$ take a finite $\varepsilon/2$-net. Eventually $\|P_kz\|_1<\varepsilon/2$ at every net point, and contractivity bounds the error elsewhere by another $\varepsilon/2$. Hence $\|P_kT\|\to0$. For each $J$, the dual norm formula and weak subseries convergence give

$$\left\|x_J-\sum_{n=0}^N\chi_J(n)x_n\right\|\le\sup_{\|f\|\le1}\sum_{n>N}|f(x_n)|=\|P_{N+1}T\|\longrightarrow0.$$

Every subseries therefore converges in norm. Problem F(ii) gives indexed summability, which is also unconditional convergence by F(i).
