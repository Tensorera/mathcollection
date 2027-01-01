# §1.7 Examples (8), Theorem 1.31

**Label:** §1.7 Examples (8), Theorem 1.31

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L144-L170) · [Markov law](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L42-L44)

Let $pP=p$ with every $p_i>0$, and let $P_{ij}^{(n)}$ denote the $(i,j)$ entry of $P^n$.

**(i) implies (iii).** Testing weak mixing on the time-zero state events gives $N^{-1}\sum_{n=0}^{N-1}p_i|P_{ij}^{(n)}-p_j|\to0$ for all $i,j$. Since $p_i>0$ and the state space is finite, the averages of $\sum_{i,j}|P_{ij}^{(n)}-p_j|$ tend to zero. Choose $n>0$ where that sum is below $\min_jp_j$. Every entry of $P^n$ is positive. This is primitivity, equivalently irreducibility and aperiodicity for a finite stochastic matrix.

**(iii) implies (iv).** Perron–Frobenius for a primitive stochastic matrix gives a simple eigenvalue $1$ with all other eigenvalues strictly inside the unit disk. The right eigenvector is the all-ones column and the normalized stationary left eigenvector is $p$. The other Jordan blocks decay under powers, giving $P^n\to\mathbf1p$.

**(iv) implies (ii).** Let $A$ specify $i_0,\ldots,i_r$ at times $a,\ldots,a+r$ and $B$ specify $j_0,\ldots,j_s$ at times $b,\ldots,b+s$. For large $n$, $d=a+n-b-s>0$. Summing over the unspecified intervening symbols using the transition law gives

```math
m(T^{-n}A\cap B)=p_{j_0}\prod_{u=0}^{s-1}P_{j_u j_{u+1}}\,(P^d)_{j_s i_0}\prod_{v=0}^{r-1}P_{i_v i_{v+1}}.
```

The middle factor tends to $p_{i_0}$, so the expression tends to $m(B)m(A)$. Empty products are one, and no division by a possibly zero block probability occurs. Blocks generate both one-sided and two-sided sigma-algebras. Finite disjoint unions followed by approximation extend the limit to all measurable sets.

**(ii) implies (i).** An ordinary null sequence has vanishing Cesàro means of its absolute values. Apply this to each mixing error.

The source's summation index at line 160 must vary with the time lag $n$, independently of the fixed state $i$.
