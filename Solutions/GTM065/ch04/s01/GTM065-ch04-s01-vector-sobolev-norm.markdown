# Chapter IV, §1 — vector-valued Sobolev norm

**Label:** Chapter IV, §1 — vector-valued Sobolev norm

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L53)

The instruction to take the scalar Sobolev norm of the pointwise Euclidean length cannot hold literally for all orders. On the real line choose $\chi\in C_c^\infty$ nonnegative and equal to one near zero. The smooth vector function $f(x)=(x\chi(x),0)$ has length $|x|\chi(x)$. Its second distributional derivative contains $2\delta_0$, so the length is not in $W^2$ although both components of $f$ are smooth and compactly supported. Already for a single complex component, pointwise modulus also loses phase information needed for derivative estimates.

In fact for every $s>0$ the triangle inequality fails even with smooth lengths. On $\mathbf R$ take $f=\chi$ and $g_N=\chi e^{iNx}/2$ in the first component. Their lengths have fixed norms, whereas $|f+g_N|=\chi h(Nx)$ with $h(t)=|1+e^{it}/2|$ smooth, periodic and nonconstant. Choose a nonzero Fourier coefficient $c_k$ with $k\ne0$. On any fixed bounded interval of $\eta$,
$$
\widehat{\chi h(N\cdot)}(kN+\eta)=\sum_\ell c_\ell\hat\chi((k-\ell)N+\eta)\longrightarrow c_k\hat\chi(\eta)
$$
uniformly by absolute summability and rapid decay. On a small interval around zero the limit is bounded away from zero, so the length norm grows at least as $N^s$. For $s<0$ the component norm of $g_N$ tends to zero by translating the Fourier integral and using dominated convergence, while its length norm stays positive. Thus even equivalence fails there. At $s=0$ Plancherel gives agreement.

The standard well-defined extension is $\|f\|_s^2=\int(1+|y|^2)^s\sum_j|\hat f_j(y)|^2dy=\sum_j\|f_j\|_s^2$. This takes the Euclidean norm of the Fourier coefficient column inside the weighted integral. It gives the derivative characterization componentwise and is equivalent to the finite sum of component norms. The sum lies between this norm and $\sqrt m$ times it by Cauchy–Schwarz for $m$ components. The unqualified pointwise-length prescription remains invalid.
