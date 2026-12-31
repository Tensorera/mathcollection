# Chapter 18 · Theorem 18.3 (Riesz Representation Theorem).

**Label:** Theorem 18.3 (Riesz Representation Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L401-L417)

**Status:** Solved

For $\varphi\in C(X)^*$, its real and imaginary parts on $C_{\mathbb R}(X)$ are bounded real-linear functionals. The real representation theorem 18.4, obtained independently from positive representation, gives regular signed measures $\mu_1,\mu_2$ for these parts. By Proposition 18.2 the measure $\xi=\mu_1+i\mu_2$ is regular. Its integral agrees with $\varphi$ on real continuous functions. Writing $f=u+iv$ with real $u,v$ and using complex linearity proves agreement on all $C(X)$.

For any regular complex measure $\xi$, $|\int f\,d\xi|\le\|f\|_\infty|\xi|(X)$. For the reverse estimate take a finite Borel partition $(A_j)$ and choose unit scalars $c_j$ with $c_j\xi(A_j)=|\xi(A_j)|$. By regularity choose disjoint compact subsets $K_j\subset A_j$ so that $|\xi|(X\setminus\bigcup_jK_j)<\varepsilon$. Normality gives pairwise disjoint open neighborhoods of these finitely many compact sets and continuous functions $0\le h_j\le1$ equal to one on $K_j$ and vanishing off the corresponding neighborhoods. Then $f=\sum_jc_jh_j$ has supremum norm at most one and agrees with $\sum_jc_j\chi_{A_j}$ on the compact union. Thus $|\int f\,d\xi-\sum_j|\xi(A_j)||\le2\varepsilon$. Taking suprema over partitions and decreasing $\varepsilon$ proves $\|\varphi_\xi\|=|\xi|(X)$. The assignment is linear by integration, and this equality applied to the difference of two representing measures gives uniqueness. It is therefore an onto isometry.
