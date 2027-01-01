# §1.2 — applications and continued fractions

**Label:** §1.2 — applications and continued fractions

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-ex01-problems-in-ergodic-theory.tex#L4-L30)

A useful application expresses observations as $f(T^jx)$, finds an invariant probability whose null sets suit the original problem, and proves ergodicity to identify long-run averages with integrals. In the continued-fraction example, $1/x=a(x)+Tx$ recursively gives the $n$th digit $a(T^{n-1}x)$ for irrational $x$ and $n\ge1$.

Write $h(x)=1/((1+x)\log2)$. Its integral on $[0,1)$ is one and it is bounded above and below by positive constants. The inverse branches $u_k(y)=1/(k+y)$, $k\ge1$, cover the domain up to endpoints. Change of variables gives the density of the pushforward as

```math
\sum_{k\ge1}h(u_k(y))|u_k'(y)|=\frac1{\log2}\sum_{k\ge1}\left(\frac1{k+y}-\frac1{k+1+y}\right)=h(y).
```

For completeness, the Gauss map is ergodic by the following bounded-distortion argument. An inverse branch of $T^n$ corresponding to a digit word is a fractional linear map $u(y)=(p_n+p_{n-1}y)/(q_n+q_{n-1}y)$, by composing the maps $u_k$. The denominators obey $q_j=a_jq_{j-1}+q_{j-2}$ with $q_0=1,q_{-1}=0$, and the determinant has absolute value one. Thus $|u'|=(q_n+q_{n-1}y)^{-2}$ has maximum-to-minimum ratio at most four. Cylinder lengths tend to zero because $q_n$ grows at least as fast as the Fibonacci sequence. If an invariant measurable set $E$ has positive measure, take an irrational Lebesgue density point in it. For its nested cylinders $C_n=u([0,1))$, the proportions of $E^c$ tend to zero by the density theorem. Invariance modulo null sets and the derivative bound give $|C_n\cap E^c|/|C_n|\ge |E^c|/4$, where bars denote Lebesgue measure. Thus $E^c$ is null.

Birkhoff's ergodic theorem applied to the indicator of the digit interval $(1/(k+1),1/k]$ gives the frequency

```math
\frac1{\log2}\int_{1/(k+1)}^{1/k}\frac{dx}{1+x}=\frac1{\log2}\log\frac{(k+1)^2}{k(k+2)}.
```

Intersecting the countably many conull sets gives simultaneous validity for every positive integer $k$. Equivalence of the measures transfers this conclusion to Lebesgue almost every point. In mechanics the corresponding observable is evaluated along a flow preserving Liouville measure. A finite invariant measure can be normalized, and ergodicity then identifies time and phase means.

**Source defect.** The digit iterate on line 16 is garbled. The displayed integral on line 25 needs the reciprocal normalization and the parenthesized lower endpoint used above. The printed final logarithmic expression is correct.
