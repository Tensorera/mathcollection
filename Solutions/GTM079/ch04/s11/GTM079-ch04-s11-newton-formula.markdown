# §4.11 — Newton’s formula and the horocycle example

**Label:** §4.11 — Newton’s formula and the horocycle example

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-sequence-entropy.tex#L24-L26)

Set $F_n=\{t_1,\ldots,t_n\}$, $b_{n,r}=|F_n+\{0,\ldots,r-1\}|$ and $a=\lim_{r\to\infty}\limsup_n b_{n,r}/n$. For a finite partition $\alpha$, sampling its length-$r$ block partition amounts to observing $\alpha$ on this union. Each observation conditional on earlier observations costs at least $h(T,\alpha)$ by the infinite-past formula. Thus $h_\Gamma(T)\ge a h(T,\alpha)$ when the rate is positive.

For the upper bound decompose the union into maximal integer intervals. Each has length at least $r$, so the entropy of its observations is at most its length times $h(T,\alpha)+\epsilon$ for all sufficiently large $r$, by ordinary block convergence. The union covers $F_n$. Hence if $a<\infty$, $h_\Gamma(T,\alpha)\le a(h(T,\alpha)+\epsilon)$. Taking suprema proves the formula, with the additional convention that $a=0$ forces every finite partition's sequence rate to vanish even at infinite system entropy. If $a=\infty$ and ordinary entropy is positive the lower bound gives infinity. Thus only zero ordinary entropy with unbounded expansion permits the stated additional information.

For $t_j=2^j$ the expansion is infinite since for fixed $r$ all but finitely many intervals are disjoint. For a product of two identical systems the sequence entropy is twice the original one. Product partitions give the lower bound, and arbitrary finite partitions are approximable in conditional entropy by rectangular grids, whose two marginal contributions are each bounded by the original supremum. Consequently a finite strictly positive value for the horocycle map separates it from its square product. For the approximation, finite unions of rectangles are dense in measure by the monotone class theorem. Approximating each atom and resolving overlaps gives a grid predictor with error $e$ tending to zero. For $q$ labels its conditional entropy cost is at most $H_2(e)+e\log q$ (record the error indicator first), hence at most this much per sample by the chain rule. Line 26 states no specific Hulse criterion to verify.

Here $r$ runs through positive integers and the outer limit exists by monotonicity. The block used is $\bigvee_{i=0}^{r-1}T^i\alpha$. Sorting the distinct times increasingly and translating each current time to zero puts all preceding terms among $T^{-j}\alpha$, $j\ge1$, as required by Theorem 4.14. This handles negative, repeated and unordered times.

**Horocycle estimate.** Specify the probability space implicit in this example. In the usual constant-curvature model the flow acts on the oriented surface's unit tangent bundle $X=\Lambda\backslash G$, $G=\mathrm{PSL}_2(\mathbb R)$, with normalized Haar measure $m$, where $\Lambda$ is a lattice. Indeed $G$ acts simply transitively on unit tangent vectors of the hyperbolic plane, and horizontal translation along the horocycle through the upward vector at $i$ gives right multiplication by $u_s=\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)$. A fixed nonzero time scaling is immaterial by diagonal conjugation and the sign choice below. The surface alone does not specify a probability system. Infinite area gives no normalized Haar probability, and arbitrary invariant probabilities would invalidate the assertion even on a smooth finite-area surface. For example take the level-two principal congruence subgroup of the modular group. It has finite index by reduction modulo two and is torsion-free in $G$ since a lift $I+2B$ of determinant one has trace $2-4\det B$, excluding $|\mathrm{tr}|<2$. Its upper unipotent translations have parameters $2\mathbb Z$. Conjugate by $\mathrm{diag}(1/\sqrt2,\sqrt2)$ to obtain period one on the orbit of the identity coset. Uniform measure there gives the identity at time one, hence zero sequence entropy also on the square.

Use a left-invariant Riemannian metric descending to $X$. Right translation by $u_s$ has Lipschitz constant at most $C(1+|s|)^2$, since in left frames its derivative is conjugation by $u_{-s}$. For a finite $q$-atom partition choose disjoint compact cores in its atoms missing total mass at most $\delta$, and choose $\rho>0$ smaller than all distances between distinct nonempty cores. Cover a compact set of mass at least $1-\delta$ by sets of diameter below $\rho/[C(1+M)^2]$, where $M$ is the largest absolute observation time. This takes at most $C_{\delta,\rho}(1+M)^6$ sets by finitely many bounded coordinate charts in dimension three. Make these into a partition by taking successive differences and adding the uncovered set. At each observation the image of a covered cell meets at most one core, so the cell predicts the label with error at most $2\delta$ by invariance. Thus for $0<\delta<1/4$ the joint entropy is at most

```math
\log(1+C_{\delta,\rho}(1+M)^6)+n[H_2(2\delta)+2\delta\log q].
```

Divide by $n$, then let $n\to\infty$ and $\delta\downarrow0$. Taking $M=n$ gives ordinary entropy zero and $M=2^n$ gives sequence entropy at most $6\log 2$ uniformly in the partition.

For positivity observe at times $-t$ as in $T^t\alpha$. Couple $x$ with $x'=xv_{1/t^2}$, where $v_b$ is lower unitriangular with lower entry $b$. Both have law $m$. At observation $-s$ they differ by right translation by

```math
u_s v_{1/t^2}u_{-s}
=I+t^{-2}\begin{pmatrix}s&-s^2\\1&-s\end{pmatrix}.
```

At $s=t$ this tends to $u_{-1}$. Choose a small relatively compact smooth ball $E$ disjoint from its translate by $u_{-1}$ even after closure. Such a ball exists since this element cannot fix every coset (its conjugacy class is nondiscrete). For large $t$ the binary labels of $E$ therefore differ with probability at least $p=m(E)>0$. At $1\le s<t$ the displacement is at most $C'(s/t)^2$ by left invariance and smoothness near the identity. The probability of differing labels is at most $C''(s/t)^2$ by the tubular neighborhood volume bound for the compact smooth boundary.

Keep only $t=2^{Lk}$, choosing $L$ so large that $C''\sum_{j\ge1}2^{-2Lj}<p/2$. By the union bound the coupled histories agree while the current labels differ with probability at least $p/2$ for all large $k$. Any predictor from that history must then err on at least one member of the pair, so its error probability is at least $p/4$. Conditional binary entropy dominates $2\log 2$ times optimal error by concavity. The chain rule on these retained observations gives a lower bound $p\log 2/(2L)$ per original sample in the limit. This proves the strict separation, since conjugacy preserves every finite joint entropy under transport of partitions.

**Spectrum in the example.** Here are details for the countable Lebesgue spectrum assertion on mean-zero $L^2$. The strongly continuous right action has no nonzero $u_s$-fixed vector there (fixed for all $s$). Indeed for such a vector $f$ the coefficient $\langle U_g f,f\rangle$ is unchanged by upper unipotents on either side. For $a>0$,

```math
u_{(a-1)/b}v_b u_{(a^{-1}-1)/b}
=\begin{pmatrix}a&0\\b&a^{-1}\end{pmatrix}.
```

Letting $b\to0$ shows that the diagonal subgroup fixes $f$ by equality in the norm identity. Conjugating $v_b$ by these diagonals contracts it to the identity as $a\to\infty$, so it too fixes $f$. These subgroups generate $G$, and invariant functions are constant by transitivity (apply Fubini to $f(xg)=f(x)$ using Haar measure in $g$).

By the spectral theorem for the one-parameter unitary group, take a finite maximal spectral measure $\mu$ on the frequency line (sum the spectral measures of a dense sequence of unit vectors with weights $2^{-j}$). It has no atom at zero by the preceding argument. Its null sets are preserved by every positive dilation by diagonal conjugacy, and by reflection by complex conjugation. Consequently it is equivalent to Lebesgue measure. Indeed averaging $\mu(c^{-1}B)$ against $e^{-c}\,dc$ on $c>0$ preserves the null sets, and by Fubini this average mixes the laws of $c\xi$ over $\xi$ of law proportional to $\mu$. Each such law for $\xi\ne0$ has positive density on its half-line and both signs have positive mass.

In the spectral representation with characters $e^{is\xi}$, each interval $[2\pi j,2\pi(j+1))$ thus contributes at least one full Lebesgue copy for time one (take one coordinate of the nonzero multiplicity fibers). Separability bounds multiplicity by countable, so it is countably infinite almost everywhere. The square product retains the two single-factor summands and adds their tensor product on mean-zero functions. Each pair of bilateral shift copies there acts on indices by $(i,j)\mapsto(i+1,j+1)$, splitting into bilateral shifts by fixed difference. Thus both systems have countable Lebesgue spectrum and both have entropy zero by the same grid argument for ordinary times.
