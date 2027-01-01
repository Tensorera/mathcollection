# 3.3.9

**Label:** 3.3.9 — replacement of a direct factor

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch03-s07-uniqueness-of-remak-decompositions.tex#L8-L16) · [Normal endomorphisms](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch03-s05-projections-and-direct-decompositions.tex#L6-L8)

Choose $j>1$ such that $f=(\theta\pi_j)|_{G_1}:G_1\to G_j$ is nontrivial. Such a restriction exists because $G_1^\theta\not\le G_1$. For $x\in G_1$ and $h\in G_j$, the two elements commute. Normality of $\theta$ gives $(x^\theta)^h=(x^h)^\theta=x^\theta$. Projecting to $G_j$ yields $f(x)\in Z(G_j)$.

The map $x\mapsto xf(x)$ is an $\Omega$-homomorphism because the two factors commute and $f$ commutes with every operator. Projection onto $G_1$ is its inverse on the image $\overline G_1$, proving that this is an indecomposable $\Omega$-subgroup isomorphic to $G_1$. It differs from $G_1$ because some $f(x)\ne1$.

Put $B=G_2\times\cdots\times G_r$. The image commutes with $B$ by centrality of $f(x)$ in $G_j$, and its intersection with $B$ is trivial by projection to $G_1$. Every $xb$ with $x\in G_1,b\in B$ equals $(xf(x))(f(x)^{-1}b)$. Thus $G=\overline G_1\times B$, giving the asserted new Remak decomposition.
