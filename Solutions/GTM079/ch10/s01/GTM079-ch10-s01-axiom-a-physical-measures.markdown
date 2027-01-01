# §10.1 Axiom A diffeomorphisms (i)–(ii)

**Label:** §10.1 Axiom A diffeomorphisms (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s01-the-qualitative-behaviour-of-diffeomorphisms.tex#L6-L18)

The passage states a theorem and leaves the differentiability order implicit. Both conclusions hold for a $C^{1+\alpha}$ Axiom A diffeomorphism ($0<\alpha\le 1$), in particular for a smooth one. If “diffeomorphism” allows $C^1$ alone, the assertion is false. We prove the smooth result first and then give a counterexample to (i) under the weaker convention.

## The smooth result

Use a smooth Riemannian metric on the compact manifold (as usual, without boundary). For an invariant compact set $L$ write $W^s(L)=\{x:d(T^n x,L)\to 0\}$.

(i) Smale's spectral decomposition splits the nonwandering set into finitely many basic hyperbolic pieces. We use the Bowen–Ruelle results for a locally maximal, transitive hyperbolic basic set $L$ of a $C^{1+\alpha}$ diffeomorphism on a compact manifold. For the unstable Jacobian potential in (ii), pressure on $L$ is nonpositive, with equality exactly for an attractor. For an attractor the unique equilibrium probability is ergodic and its basin of empirical convergence has full volume in $W^s(L)$. Otherwise $W^s(L)$ has volume zero. These results apply to each spectral piece, which has the stated basic-set properties, including when the dynamics has a cyclic decomposition. The Hölder regularity used here holds because $DT$ is Hölder and the invariant bundles on a compact hyperbolic set of such a map are Hölder (possibly with smaller exponent). If the almost-everywhere convergence theorem is stated for individual continuous observables, intersect the full-measure sets for a countable uniformly dense subset of $C(M,\mathbb R)$ and use uniform approximation.

Every forward orbit approaches the nonwandering set, since each accumulation point is nonwandering by repeated visits. The finitely many disjoint compact invariant pieces have positive pairwise separation when there is more than one. By uniform continuity, once the orbit stays sufficiently close to their union it cannot change which piece is nearest. Thus their stable sets cover $M$. The attracting basins are open and nonempty, so each physical probability has a positive-measure basin, and their union is conull. Each $B_j$ is Borel by metrizability of weak convergence and continuity of the empirical measure maps. Riemannian volume and chart Lebesgue measure have the same null sets by the positive local volume density. Distinct basins are disjoint by uniqueness of a weak limit.

(ii) On the nonwandering set put $\phi(x)=-\log|\det(DT_x|_{E_x^u})|$. Use determinant one in dimension zero. The unstable bundle is continuous on that compact set, so the function extends continuously to the manifold. By recurrence applied to a countable base, every invariant probability is supported on the nonwandering set, making the choice of extension irrelevant. The Bowen–Ruelle pressure theorem gives pressure zero on attracting pieces and strictly negative pressure on the remaining basic pieces. On each attracting piece the equilibrium probability for this geometric potential is its physical probability. To pass to the whole manifold, decompose any invariant probability into its restrictions to pieces of positive mass, normalized and weighted by those masses. By affinity of entropy (Theorem 8.1) and linearity of integration the free energy is the same weighted average of the component free energies. Since (i) ensures there is an attractor, the global variational supremum (Theorem 9.10) is zero, attained on every attractor, and equality requires every positive-weight restriction to maximize there. An ergodic probability is supported on one basic piece, so the listed physical probabilities are exactly the ergodic equilibrium states.

## A counterexample in class $C^1$

Positive volume of a saddle horseshoe alone would leave open the possibility of additional physical measures. We modify the fat Cantor set construction so that **one continuous observable has divergent averages on a set of positive area**. Only the expanding coordinate needs a Cantor set of positive length.

### A law on itineraries

Use four symbols $a=(b,c)\in\{0,1\}^2$ in lexicographic order. On one-sided sequences define a probability $\nu$ as follows. Start the first bit $b$ with a fair choice, then alternate runs of zeros and ones with independent identically distributed lengths $L_1,L_2,\ldots$, independent of the start, having tail and masses
$$
S(k)=\Pr(L_i\ge k)=\frac{1}{1+\log k},\qquad p_k=S(k)-S(k+1),\qquad k\ge1.
$$
The second bits $c$ are independent fair bits independent of this process. Every cylinder $[w]$ of length $n$ has positive mass at most $2^{-n}$.

Almost surely the averages of the first bit have liminf zero and limsup one. Indeed, among the first $N$ runs require an odd index in the first half with length in $[e^{2N},e^{3N})$, an even index in the second half with length at least $e^{4N}$, and all other lengths less than $e^N$. Write $E_N$ for this event and $s_j=S(\lceil e^{jN}\rceil)\sim 1/(jN)$. Taking $N$ through multiples of four, the choices of the two indices give disjoint events, so
$$
\Pr(E_N)=\frac{N^2}{16}(s_2-s_3)s_4(1-s_1)^{N-2}
\longrightarrow \frac{e^{-1}}{384}.
$$
Thus $\Pr(\limsup E_N)\ge e^{-1}/384$ by continuity from above for the tail unions. At the ends of the two specified runs, the ratios of preceding time to run length are bounded respectively by $Ne^{-N}$ and $(Ne^N+e^{3N})e^{-4N}$. Thus along this limsup both extremes occur as subsequential limits. The property of having both extremes is unchanged by changing finitely many run lengths or flipping the starting bit, so Kolmogorov's zero-one law for the independent lengths gives the claim.

For a symbol $a$ and sequence $z$ let $q_a(z)$ be $p_1/2$ if the first bits of $a$ and $z_1$ differ. If they agree and the initial run of $z$ has length $k$, put
$$
q_a(z)=\frac{p_{k+1}}{2p_k},
$$
using $1/2$ for an infinite run. These functions are continuous and satisfy $0<m\le q_a\le 1/2$ for a common $m$. Indeed $p_k$ is the integral of the decreasing function $1/(t(1+\log t)^2)$ from $k$ to $k+1$, so $p_{k+1}/p_k\to1$. For every Borel set $E$ of sequences,
$$
\nu(aE)=\int_E q_a\,d\nu,\qquad aE=\{az:z\in E\}.
$$
On cylinders specifying the end of the first run, prefixing either adds a run of length one or increases the first length from $k$ to $k+1$. The starting choices have equal weight and the extra fair bit contributes $1/2$. This proves the identity on each such run class by cylinder uniqueness, and infinite initial runs are null on both sides.

### Realizing the law by length

Assign signs $\sigma_a=+1,-1,+1,-1$ in the given order. Put $C_n=1/2+1/(2(n+1))$. Starting with $I_\varnothing=[0,1]$, give each word $w$ of length $n$ a closed interval of length $C_n\nu([w])$. Inside $I_w$ put the four children $I_{wa}$ in symbol order if the product of the signs in $w$ is positive, and in reverse order otherwise. Use both outer endpoints and three equal open gaps, each of length
$$
d_n\nu([w]),\qquad d_n=(C_n-C_{n+1})/3.
$$
The lengths add up. Intersecting the nested levels gives a Cantor set $K$ homeomorphic to the sequence space via the nested-interval map $\pi$, since the mesh tends to zero and the children are separated. Summing descendant lengths and taking limits gives
$$
|K\cap I_w|=\tfrac12\nu([w]).
$$
Thus normalized length on $K$ is $\pi_*\nu$.

We construct $C^1$ contractions $g_a:[0,1]\to I_a$ inducing $z\mapsto az$. On $K$ this prescription has order sign $\sigma_a$ by the child order, and takes the endpoints of each gap in $I_w$ to the endpoints of the corresponding gap in $I_{aw}$. Prescribe the absolute derivative $D_a(\pi z)=q_a(z)$. On such a gap prescribe mean
$$
r=\frac{d_{n+1}}{d_n}\frac{\nu([aw])}{\nu([w])}
=\frac{n+1}{n+3}\frac{\int_{[w]}q_a\,d\nu}{\nu([w])}
\in[m/3,1/2].
$$
If the endpoint values are $u,v$, use linear ramps on the first and last fractions $\eta$ of the gap to and from a constant middle value
$$
\frac{r-\eta(u+v)/2}{1-\eta},\qquad 0<\eta<\min(m/3,1/4).
$$
This has the required mean and is uniformly bounded away from zero and one. The resulting $D_a$ is continuous even at accumulation points of gaps. Indeed the oscillation of $q_a$ on length-$n$ cylinders tends uniformly to zero and $(n+1)/(n+3)\to1$, so the middle values differ from both endpoint values by uniformly vanishing amounts at deep levels.

Integrate $\sigma_a D_a$ starting at the left endpoint of $I_a$ for positive sign and the right endpoint for negative sign. This gives precisely $g_a(\pi z)=\pi(az)$. In fact, between any two points of $K$ the integral of $D_a$ over the Cantor part equals the length of its prefixed image by the Borel identity above. Each intervening gap contributes exactly its image length. These parts exhaust the interval between the prescribed images by monotonicity and bijectivity of prefixing onto $K\cap I_a$. This proves the claim including the range, and $0<\inf |g_a'|\le\sup |g_a'|<1$.

### A global horseshoe

Extend the $g_a$ linearly with their endpoint derivatives to $J=[-h,1+h]$ for small $0<h<1/4$. The intervals $H_a=g_a(J)$ remain disjoint and lie in $\operatorname{int}J$ by the strict contraction bound and the original gaps. Let $Q=[-10,10]^2$. We construct an embedding $F$ of a neighborhood of $Q$ taking $Q$ into its interior. Write $F_1$ for its horizontal coordinate. On $H_a\times[-10,10]$ require
$$
F(x,y)=(g_a^{-1}(x),\,j_a+\sigma_a\epsilon y),\qquad j_a=0,1,2,3
$$
in symbol order, with small $\epsilon>0$. Elsewhere in $Q$ require $F_1\notin J$. On the two tails $x\le-h$ and $x\ge1+h$ use respectively
$$
F(x,y)=(-3+(x+h)/10,\epsilon y),\qquad
F(x,y)=(-3-(x-1-h)/10,3-\epsilon y).
$$

Here are construction and extension details to ensure that no extra recurrence is assumed away. Draw a simple regular $C^2$ curve with horizontal passes from $-2$ to $3$ at heights $0,1,2,3$, traversed alternately to the right and left. Join successive ends by turns beyond the corresponding end, extending the first and last passes left to $-5$. For example for a right turn use unit tangent angle $\theta(t)=\pi(3t^2-2t^3)$, $0\le t\le1$, with constant speed chosen to give vertical rise one. Symmetry gives zero net horizontal displacement, the interior is strictly to the right, and curvature vanishes at the ends. The speed is $1/\int_0^1\sin\theta(t)\,dt<6$ since $\sin\theta>1/2$ on $[1/3,2/3]$. Reflect for a left turn. Thus the curve lies inside $Q$.

Parametrize this curve by arc length $s$ as $\gamma(s)$ with left unit normal $N(s)$. Take
$$
F(x,y)=\gamma(s(x))+\epsilon y N(s(x)).
$$
On the specified strips and tails choose $s(x)$ to give exactly the prescribed horizontal coordinates. These prescriptions increase in arc length with positive continuous derivative and leave positive arc lengths between successive pieces. Fill each intervening parameter interval by integrating a positive continuous speed with the required endpoint speeds and integral (use short linear ramps and a constant middle speed). Extend slightly past the tails. The tubular neighborhood theorem for a compact embedded $C^2$ arc, or local invertibility along the arc and compactness, gives an orientation-preserving $C^1$ embedding for sufficiently small $\epsilon$. The normal is vertical along the straight parts and the turns are separated horizontally from $J$, so there are exactly the required crossings.

For clarity, this embedding on $Q$ agrees there with a $C^1$ diffeomorphism $T$ of the plane of the form $T(z)=\Psi(\lambda z)$, where $0<\lambda<1$ and $\Psi$ is a diffeomorphism supported in $\operatorname{int}Q$. To see this, connect $\lambda\,\mathrm{id}$ to $F$ by a continuous path of $C^1$ embeddings of a slightly larger closed square into $\operatorname{int}Q$. First translate the small copy to center $F(0)$ and change its linear part from $\lambda I$ to $\lambda DF(0)$ along a scaled path in $\mathrm{GL}^+(2,\mathbb R)$. Next use
$$
F(0)+\lambda\,\frac{F(tz)-F(0)}{t},\qquad 0<t\le1,
$$
continuous in $C^1$ at zero with the preceding affine limit. Finally increase the factor in $F(0)+\lambda(F(z)-F(0))$ to one. Small enough $\lambda$ works by compactness and convexity. For a fixed path member $A$ and a nearby member $B$, extend the change on $A(Q)$ by
$$
u\longmapsto u+\chi(u)(B-A)(A^{-1}u),
$$
with a smooth cutoff equal to one on $A(Q)$ and supported inside the image of the larger square, using zero perturbation outside. This is a global diffeomorphism since the perturbation has derivative norm less than one for $B$ close enough (solve for the inverse by contraction). Thus equivalence under postcomposition on $Q$ by diffeomorphisms supported in $\operatorname{int}Q$ has open classes along the path, hence just one class by connectedness. This gives the required $\Psi$. For $z$ outside $\lambda^{-1}Q$, $T(z)=\lambda z$. At infinity the homothety extends in inversion coordinates by multiplication by $1/\lambda$, giving a hyperbolic source on $S^2$.

Every finite point eventually enters $\operatorname{int}Q$ and stays there. Indeed the iterates shrink by $\lambda$ until the scaled point lies in $Q$, which $\Psi$ maps onto itself, and $F(Q)\subset\operatorname{int}Q$. Finite points outside $Q$ are wandering, since a neighborhood enters the trapping square in bounded time and the finitely many earlier returns can be excluded by shrinking it (the point is nonperiodic). Within $Q$, leaving $J$ horizontally leads to the left tail in at most one more step, and the left tail contracts to a hyperbolic fixed sink. Points attracted to the sink other than the sink are wandering by the same argument with a small trapping neighborhood of the sink.

Consequently every remaining nonwandering point has its entire orbit in $J\times[-10,10]$, by invariance of the nonwandering set. The maximal invariant set there is conjugate to the two-sided full four-shift. Indeed the successive strips give the symbols, the future determines the horizontal coordinate by nested compositions of the $g_a$ on $J$, and the past determines the vertical coordinate by nested compositions of $y\mapsto j_a+\sigma_a\epsilon y$. Both shrink uniformly, so every itinerary gives exactly one point, continuously, and the horizontal coordinate is $\pi$ of its future. Periodic sequences are dense, hence the whole set is nonwandering. The displayed strip maps give uniform horizontal expansion and vertical contraction. Together with the isolated source and sink this proves hyperbolicity of the nonwandering set and density of periodic points there, i.e. Axiom A.

### Failure of the conclusion

Choose a continuous function on $S^2$ equal to the first bit of $a$ on each of the four disjoint compact strips $H_a\times[-10,10]$ (Tietze extension). For $x=\pi z$ and **every** $|y|\le10$, the forward itinerary of $(x,y)$ is $z$ by the strip formulas. Thus the averages of this function diverge for area-almost every point of $K\times[-10,10]$, a set of positive area. None of these divergent orbits belongs to any $B_j$. This disproves (i) and hence the existence of a family fulfilling (i)–(ii) in class $C^1$, regardless of the potential.

In fact the geometric potential in (ii) also has ergodic equilibrium states of zero basin volume here. Use a metric Euclidean near $Q$. On the two-sided shift restrict the first bit to be constantly zero and take independent fair second bits. The resulting ergodic probability has entropy $\log 2$ and unstable derivative of absolute value $2$ since $q_a=1/2$ there. Its free energy is zero. Ruelle's entropy inequality for a $C^1$ diffeomorphism of a compact manifold bounds every invariant probability's entropy by the integral of the sum of positive Lyapunov exponents with multiplicities. Here that integral equals $\int -\phi\,d\mu$ by the hyperbolic splitting and the ergodic theorem applied to the log unstable Jacobian on the nonwandering set. Hence this probability is an equilibrium state. Its basin is null since in $Q$ points staying forever in the strip system have horizontal coordinate in $K$ and almost all of them have divergent averages, while points leaving the strip system tend to the sink. Countably many inverse images preserve nullity under a $C^1$ diffeomorphism, and the source is a singleton.
