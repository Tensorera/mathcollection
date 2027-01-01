# 15.2.2 (remainder estimate and limiting measures)

**Label:** 15.2.2 (remainder estimate and limiting measures)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L114-L141)

The counting estimate gives, uniformly in frequency,

```math
|c_N(n)|\leq\sum_{s=2}^N(Bb)^s\leq\frac{B^2b^2}{1-Bb}\leq\frac1{6t^2B^2}=\frac b{2t}.
```

The last step uses $b=1/(3tB^2)$ and $Bb\leq1/3$. The lower summation index $s=n$ printed in (15.2.7) must be $s=2$, since the remainder consists of all terms with at least two nonconstant factors.

Positivity gives $\|t_N\|_1=\widehat t_N(0)=1+c_N(0)\leq1+b/(2t)$. Weak-star compactness of the measure ball and separability of $C(T)$ give a subsequence converging to a positive measure $\mu_j$. If $E_j$ is finite, use its final product directly. Each fixed frequency in $E_j$ eventually occurs among the singleton terms with prescribed coefficient $\phi(n)$. A frequency of $E\setminus E_j$ has no singleton term and is nonzero. Passing to the limit therefore gives errors at most $b/(2t)$ from the desired value on $E_j$ and from zero on $E\setminus E_j$.

The pieces are disjoint, so $\mu=\sum_j\mu_j$ satisfies $|\widehat\mu(n)-\phi(n)|\leq b/2$ on $E$. Scaling by $1/b$ approximates the unit signs to error at most $1/2<1$, as required in 15.1.5.
