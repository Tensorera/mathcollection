# Theorem 10.2 (Multiplicative Ergodic Theorem)

**Label:** Theorem 10.2 (Multiplicative Ergodic Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L106-L126)

Write $A_n(x)=A(T^{n-1}x)\cdots A(x)$. The base space denoted by $\lambda$ in the first line is $X$, the vector in (d) is $v$, and the hatted and unhatted exponents denote the same numbers.

For $1\leq j\leq k$ the exterior-power products satisfy $\log^+\|\bigwedge^j A(x)\|\leq j\log^+\|A(x)\|$ in Euclidean operator norms. Corollary 10.1.1 gives invariant almost-everywhere limits $b_j$ of $n^{-1}\log\|\bigwedge^j A_n\|$. Since this norm is the product of the largest $j$ singular values, successive differences $b_j-b_{j-1}$ with $b_0=0$ give the decreasing singular-value exponents through the first value $b_j=-\infty$ if any (then $b_{j-1}$ is finite). All subsequent singular-value exponents are then $-\infty$ by ordering and the finite upper growth bound. These exponents are measurable and invariant. Grouping equal values gives (a), (b) and the measurability assertion (e), as candidates for the vector-growth exponents.

Use $\log 0=-\infty$. Norm equivalence permits the Euclidean choice throughout. By integrability,
$\sum_n m\{\log^+\|A(T^nx)\|>n\epsilon\}<\infty$ for every $\epsilon>0$ (compare with the tail integral). Thus $\log^+\|A(T^nx)\|=o(n)$ almost everywhere by Borel–Cantelli. Intersect the set of these conclusions, singular-value convergence and invariance with all its forward preimages to obtain $B$.

Fix $x\in B$, suppress $x$, and write $a_i=\lambda^{(i)}$. Let $P_i(n)$ project onto the right singular directions of $A_n$ in the block with limiting rate $a_i$, using the ordered list with multiplicities. For large $n$ distinct blocks are separated. These projections are measurable on each stratum of fixed multiplicities by spectral calculus for $A_n^*A_n$ (use zero when a boundary is tied). Write $u_i(n),l_i(n)$ for the largest and smallest singular values in the block. For $j>h$,
$$
\|P_j(n+1)P_h(n)\|\le
\frac{\|A(T^nx)\|u_h(n)}{l_j(n+1)}.
$$
Indeed the images of the different right singular blocks at time $n+1$ are orthogonal. The upper exponential rate of this bound is at most $a_h-a_j$, including $-\infty$.

Put $Q_i(n)=\sum_{h\le i}P_h(n)$. For $i<s$, the estimate makes $\|(I-Q_i(n+1))Q_i(n)\|$ exponentially small. The squared Hilbert–Schmidt norm of $Q_i(n+1)-Q_i(n)$ is twice that of this cross product by expanding the trace and using equal ranks. Hence $Q_i(n)$ converges to a measurable projection $Q_i$ of unchanged rank. The limits are nested, with $Q_0=0,Q_s=I$. Set $V^{(i)}=\operatorname{ran}Q_i$.

We need separate bounds for leakage into each faster block. Fix a unit $v\in V^{(i)}$ and put $z_h(n)=\|P_h(n)v\|$. Choose $c_h=a_h$ for finite rates and replace any $-\infty$ by an arbitrary finite number below all finite rates. For $j>i$ put $y_j(n)=\|(I-Q_{j-1}(n))v\|$. Projecting the decomposition at time $n$ onto the fast space at $n+1$ gives, for any $\epsilon>0$ and all large $n$,
$$
y_j(n+1)\le y_j(n)+\sum_{h<j} s e^{n(c_h-c_j+\epsilon)}z_h(n).
$$
To bound $y_j(n)$ from its zero limit we need the reverse inequality. For each $h<j$, the reverse cross term $\|(I-Q_{j-1}(n))P_h(n+1)\|$ need not follow directly from the displayed estimate. Instead use the following forward argument.

Write $F_n=I-Q_{j-1}(n)$. For $w\in\operatorname{ran}F_n$, $\|F_{n+1}w\|\ge (1-\delta_n)\|w\|$ with $\delta_n=\|F_{n+1}-F_n\|$ summable. Thus by the reverse triangle inequality
$$
(1-\delta_n)y_j(n)\le y_j(n+1)+\sum_{h<j}s e^{n(c_h-c_j+\epsilon)}z_h(n).
$$
Iterating to infinity bounds $y_j(n)$ by a constant times the tail sum of the error terms, since the products of $(1-\delta_n)^{-1}$ are bounded from any sufficiently late start and $y_j(n)\to0$. Induct upwards on $j>i$. For $h\le i$ use $z_h\le1$, and for $i<h<j$ use the inductive bound $z_h(n)\le y_h(n)\le e^{n(c_i-c_h+\epsilon)}$ eventually. The tail is then $O(e^{n(c_i-c_j+2\epsilon)})$ for sufficiently small $\epsilon$. Letting $\epsilon$ decrease to zero proves the required upper rate $c_i-c_j$.

Now $\|A_nv\|\le\sum_h u_h(n)z_h(n)$ has upper rate at most $c_i$, hence at most $a_i$ by allowing the replacement to tend to $-\infty$. If $v\notin V^{(i-1)}$, then $z_i(n)$ tends to a positive number, so $\|A_nv\|\ge l_i(n)z_i(n)$ gives the matching lower bound for finite $a_i$. Scaling gives (c)–(d) simultaneously for all nonzero vectors. Consequently $V^{(i)}$ consists exactly of vectors of upper rate at most $a_i$. The identity $A_n(Tx)A(x)v=A_{n+1}(x)v$ and invariance of the rates now give (f), including vectors killed by $A(x)$.
