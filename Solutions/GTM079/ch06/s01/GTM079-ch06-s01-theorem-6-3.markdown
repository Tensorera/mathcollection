# Theorem 6.3 (Riesz Representation Theorem)

**Label:** Theorem 6.3 (Riesz Representation Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L60-L66)

Construct a compact coding space for the functional. For each $n\ge1$ choose a finite continuous partition of unity $p_{n,1},\ldots,p_{n,k_n}$ with nonnegative terms and supports of diameter below $2^{-n}$. Such partitions follow by covering $X$ with sufficiently small open balls and normalizing the functions $d(x,X\setminus B)$, with a constant function allowed for $B=X$. The supports are contained in the closed balls. Remove identically zero terms.

On $Y=\prod_{n\ge1}\{1,\ldots,k_n\}$ assign the initial cylinder $[i_1,\ldots,i_N]$ mass $J(\prod_{n=1}^Np_{n,i_n})$. Positivity makes these numbers nonnegative, and summing over the last index gives the previous cylinder mass by linearity and the partition identity. Total mass is $J(1)=1$. This defines a finitely additive probability on finite unions of cylinders. A disjoint countable union of such clopen sets whose union is again clopen is necessarily a finite union of nonempty terms by compactness. Thus the assignment is a premeasure, and the measure extension theorem gives a probability $P$ on the product Borel algebra.

Discard the countable union of cylinders of mass zero. For every remaining sequence $i$, each initial product is nonzero somewhere, so the compact sets $F_N(i)=\bigcap_{n=1}^N\operatorname{supp}p_{n,i_n}$ are nonempty and nested, with diameters below $2^{-N}$. Their intersection is a single point $q(i)$. Choose $x_{n,j}\in\operatorname{supp}p_{n,j}$. Then $x_{n,i_n}\to q(i)$ on this conull set. Defining $q$ arbitrarily on its null complement gives a measurable map. Put $\mu=q_*P$.

For $f\in C(X)$ uniform continuity implies $\sum_j f(x_{n,j})p_{n,j}\to f$ uniformly, since the terms contributing at $x$ use points within $2^{-n}$ of $x$. The marginal probabilities are $P(i_n=j)=J(p_{n,j})$ by summing earlier coordinates. Therefore

$J(f)=\lim_n\sum_j f(x_{n,j})J(p_{n,j})=\lim_n\int_Y f(x_{n,i_n})\,dP=\int_X f\,d\mu$.

The first limit uses continuity of $J$ and the last uses bounded convergence. Theorem 6.2 gives uniqueness.
