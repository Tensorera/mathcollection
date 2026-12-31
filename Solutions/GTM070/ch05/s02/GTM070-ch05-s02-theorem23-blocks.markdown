# Theorem 2.3. Equations (2.2)–(2.5)

**Label:** Theorem 2.3. Equations (2.2)–(2.5)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s02-ex02-exercises.tex#L122-L175)

Write $D=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)$ on the cone decomposition, so the differential has matrix $\left(\begin{smallmatrix}-\partial&0\\f&\partial'\end{smallmatrix}\right)$. Expanding $dD+Dd=1$ gives the four identities, with indices determined by the cone degrees,

```math
\begin{aligned}
-\partial a-a\partial+bf&=1,\\
-\partial b+b\partial'&=0,\\
fa+\partial'c-c\partial+ef&=0,\\
fb+\partial'e+e\partial'&=1.
\end{aligned}
```

The second equation says $b_n:K'_n\to K_n$ is a chain map. The first gives $bf-1=\partial a+a\partial$ on the unshifted $K$, with homotopy in degree $r$ equal to $a_{r+1}$. The fourth gives $1-fb=\partial'e+e\partial'$. Thus $b=D^{12}$ is a chain homotopy inverse of $f$. A cone contraction exists under the theorem's hypotheses because the cone sequence makes the cone acyclic, its groups are free, and Lemmas 2.5 and 2.4 then apply.

**Source defect.** In line 146 the second term of (2.2) should be $-D_{n-1}^{11}\partial_{n-1}$, since $\partial_{n-1}$ has codomain $K_{n-2}$. The printed $D_n^{11}$ there has domain $K_{n-1}$.
