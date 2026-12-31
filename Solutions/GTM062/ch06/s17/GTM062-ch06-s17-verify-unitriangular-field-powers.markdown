# Powers in UT_n(K) over a field of characteristic zero.

**Label:** Powers in UT_n(K) over a field of characteristic zero.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss03-torsion-free-nilpotent-groups.tex#L12)

**Status:** Solved

Let $a=I+N$ with $N^n=0$, and define $P(\mu)=\sum_{j=0}^{n-1}\binom\mu jN^j$. Since $K$ has characteristic zero, all factorial denominators are invertible. The constant term is $I$ and every other term is strictly upper triangular, so $P(\mu)\in\mathrm{UT}_n(K)$.

Each entry of $P(\mu+\nu)-P(\mu)P(\nu)$ is a polynomial in $\mu,\nu$ over $K$. It vanishes at every pair of nonnegative integers by ordinary integer powering. A bivariate polynomial over a characteristic-zero field vanishing on this grid is zero, by applying the univariate root bound successively in each variable. Thus $a^{\mu+\nu}=a^\mu a^\nu$ for all $\mu,\nu\in K$.

Similarly the entries of $\sum_{j=0}^{n-1}\binom\nu j(P(\mu)-I)^j-P(\mu\nu)$ are polynomials vanishing on the same grid. Hence $(a^\mu)^\nu=a^{\mu\nu}$. Taking $\mu=1/m$ and $\nu=m$ gives $(a^{1/m})^m=a$ for every positive integer $m$, proving divisibility. Torsion-freeness follows because the first nonzero superdiagonal of $N$ is multiplied by $m$ in $(I+N)^m-I$ and cannot vanish for $m>0$.
