# 15.1.2

**Label:** 15.1.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L29-L62)

For a finite set $F$ and normalized Fejér kernel $F_N$, put

```math
t=F_N+\sum_{n\in F}(1-\widehat F_N(n))e_n.
```

The coefficients on $F$ are exactly one. Elsewhere they are the Fejér coefficients, in $[0,1]$. Since $\|F_N\|_1=1$ and $\|e_n\|_1=1$, the norm is at most $1+\sum_{n\in F}(1-\widehat F_N(n))$. The finite sum tends to zero as $N\to\infty$. This proves the assertion.

For the positivity remark, if $t\geq0$ and $\widehat t(0)=\widehat t(n_0)=1$ for $n_0\ne0$, then $\int t(x)(1-\cos n_0x)\,dx=0$. Nonnegativity forces $t=0$ almost everywhere outside a finite set, contradicting its mass one.

**Source defect.** Even when $0\notin F$ and $F$ is nonempty, a nonnegative $t$ satisfying all the original coefficient conditions is impossible. Indeed $1=|\widehat t(n_0)|\leq\widehat t(0)\leq1$, giving the same contradiction. The construction in the remark works only with the upper bound at frequency zero relaxed. With $P=F\cup(-F)$, $d_n=1-\widehat F_N(n)$ and $D=\sum_{n\in P}d_n$, the polynomial $F_N+\sum_{n\in P}d_ne_n+D$ is nonnegative because the middle sum is real and at least $-D$. Its coefficients on $F$ are one, but its constant coefficient and $L^1$ norm are $1+D$, which can be made at most $1+\varepsilon$.
