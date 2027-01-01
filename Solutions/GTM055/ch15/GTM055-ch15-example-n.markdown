# Chapter 15 · Example N.

**Label:** Example N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L616-L650)

**Status:** Solved

If $f\in\mathcal D_K(U)$, every derivative vanishes on the open set $U\setminus K$. Consequently for any compact $L\subset U$, $\sigma_{L,m}(f)\leq\sigma_{K,m}(f)$. The latter pseudonorms themselves occur among the ambient defining pseudonorms. This proves equality of the two topologies on $\mathcal D_K(U)$. This space is closed in $C^\infty(U)$ because it is the intersection of the kernels of the continuous point evaluations outside $K$. It is therefore Fréchet. For $K\subset K'$ the derivative suprema over $K'$ and $K$ agree on $\mathcal D_K(U)$, proving coherence. Finite unions direct the compact sets, and every test function belongs to a stage.

By Proposition 15.13 a functional $T$ is a distribution precisely when every stage restriction is continuous. Since $\sigma_{K,m}$ increases with $m$, any finite collection of its bounds can be replaced by the largest order and smallest radius. Scaling then gives the equivalent condition $|T\varphi|\leq C_K\sigma_{K,m_K}(\varphi)$ on each stage. Both constants and orders may depend on $K$.

For the support assertion take a compact exhaustion $H_n$ with interiors covering $U$. If no common compact supports the sequence, the same holds after dropping any finite initial segment. Start with $K_1\supset H_1$. Given $K_n$, choose $k_n>k_{n-1}$ and $x_n\notin K_n$ with $\varphi_{k_n}(x_n)\ne0$. Choose a compact $K_{n+1}$ whose interior contains $K_n\cup H_{n+1}\cup\{x_n\}$. This gives (i)–(iii). Write $L_n=K_{n+1}\setminus K_n$ and $a_n=|\varphi_{k_n}(x_n)|$. The sum $p(\varphi)=\sum_n a_n^{-1}\sup_{L_n}|\varphi|$ has only finitely many nonzero terms for each compactly supported $\varphi$, and each term is a pseudonorm. If $K\subset K_N$, its restriction to $\mathcal D_K$ is bounded by $(\sum_{n<N}a_n^{-1})\sigma_{K,0}$. Thus $p$ is continuous in the inductive limit topology, whereas $p(\varphi_{k_n})\geq1$. This contradicts convergence to zero.

The inclusion into $C^\infty(U)$ is continuous by the stage criterion. To see strict refinement, choose nonzero smooth bumps with compact supports escaping every compact subset of $U$, using an exhaustion and successive points outside its members. All derivatives vanish eventually on each fixed compact, so the bumps converge to zero in the relative topology. Their supports have no common compact, excluding convergence in the inductive limit topology.
