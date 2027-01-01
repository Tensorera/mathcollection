# 16.6 (homomorphisms other than evaluations)

**Label:** 16.6 (homomorphisms other than evaluations)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L18)

Each evaluation $\chi_n(\phi)=\phi(n)$ is multiplicative and continuous by (16.6.2). Choose a free ultrafilter $\mathcal U$ on $\mathbb Z$ and define $\chi(\phi)=\lim_{n\to\mathcal U}\phi(n)$. This limit exists because every symbol is bounded and its closed range lies in a compact disk. Continuity of addition and multiplication gives linearity and multiplicativity of the ultralimit. Also $\chi(1)=1$ and $|\chi(\phi)|\leq\|\phi\|_\infty\leq\|\phi\|_{p,p}$.

For every $j$, the sequence $d_j=1_{\{j\}}$ is the transform of $e_j\in L^1$, so it belongs to the algebra. Freeness gives $\chi(d_j)=0$, whereas $\chi_j(d_j)=1$. Thus $\chi$ is a nonzero continuous complex homomorphism distinct from every integer evaluation. The homomorphism notation at line 18 should read $\phi\mapsto\phi(n)$ for fixed $n$.
