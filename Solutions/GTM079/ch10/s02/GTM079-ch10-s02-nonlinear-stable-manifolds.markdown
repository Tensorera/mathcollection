# §10.2 Nonlinear stable manifolds

**Label:** §10.2 Nonlinear stable manifolds

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s03-remarks.tex#L62)

The assertion with **smooth submanifolds** is false under the $C^1$ hypothesis of Theorem 10.4, even if we can choose $B$ anew. Here smooth has its usual meaning $C^\infty$, and the obstruction already applies to $C^2$. There is also a separate issue with prescribing an arbitrary $B$ satisfying just Theorem 10.4. We give the positive stable manifold statement first, then treat both obstructions. In the counterexamples we require only disjointness, coverage of $B$ and the stated tangencies, even allowing injectively immersed leaves.

### The stable manifold interpretation

For any diffeomorphism put $x\sim_s y$ when $\limsup_{n\to\infty}n^{-1}\log d(T^nx,T^ny)<0$, allowing $-\infty$. This is symmetric and reflexive, and the triangle inequality shows that exponential convergence of two successive pairs implies exponential convergence of the third. Thus its classes are disjoint or equal and $T$ carries each class to the class of the image point.

Suppose $T$ is a $C^{1+\alpha}$ diffeomorphism, $0<\alpha\le1$, of a compact smooth Riemannian manifold without boundary. Take the invariant set of two-sided Lyapunov regular points. We use the invertible multiplicative ergodic theorem with integrable $\log^+\|DT\|$ and $\log^+\|DT^{-1}\|$, both bounded here. For each invariant probability it gives almost everywhere an equivariant splitting into spaces $E_i$ with exponents $\lambda_i$ and the following estimates. For each $\epsilon>0$, at $z=T^j x$, the splitting projections have norms at most $K_\epsilon(z)$ and
$$
 \|D_zT^n|_{E_i(z)}\|\le K_\epsilon(z)e^{n\lambda_i+\epsilon |n|}
 \quad(n\in\mathbb Z),\qquad
 \log K_\epsilon(T^j x)=o(|j|).
$$
These are simultaneous Borel conditions. Indeed the forward and backward flags can be read from the eigenspaces of the limits of $((D_xT^{\pm n})^*D_xT^{\pm n})^{1/(2n)}$ as $n\to\infty$ by the same theorem. Intersect the forward flag up to eigenvalue $e^{\lambda_i}$ with the backward flag up to eigenvalue $e^{-\lambda_i}$ to obtain $E_i$. Require existence of the limits, the splitting and equivariance with constant exponents along the orbit, and the estimates for positive rational $\epsilon$, using the supremum of the indicated norm ratios, projection norms and $1$ for $K_\epsilon$. Thus one set works for **every** invariant probability. Intersect it with all integer translates of the original $B$. By (d),
$$
 V^{(q(x))}(x)=\{0\}\cup\{v\ne0:\lim_{n\to\infty}n^{-1}\log\|D_xT^n v\|<0\}
 =\bigoplus_{\lambda_i<0} E_i(x).
$$

We use Pesin's local stable manifold theorem in its pointwise form for the above regular orbits of a $C^{1+\alpha}$ diffeomorphism. For a cut $-a<0$ strictly above all negative exponents and below the remaining ones, it gives local open stable disks $D_a(z)$ tangent at $z$ to the sum below the cut, with $T D_a(z)\subset D_a(Tz)$. Given $b>a$ with all negative exponents strictly below $-b$, the disks can be chosen so their points track $z$ at a rate $O(e^{-bn})$, locally uniformly on the disk. Conversely, $d(T^n w,T^n z)\le r_a(z)e^{-an}$ for all $n\ge0$ implies $w\in D_a(z)$, with positive radii satisfying $\log r_a(T^j x)=o(|j|)$. The disks are $C^1$, smooth for smooth $T$. The extreme cuts give a point for the empty stable sum and open disks for the full sum. Zero exponents are allowed above the cut.

For clarity, these local characterizations also give compatibility. The pullbacks $T^{-j}D_a(T^jx)$, $j\ge0$, are nested by open inclusions (equal dimensions and the inverse function theorem). A point tracking $x$ as $O(e^{-cn})$ with $c>a$ enters them since $C e^{-cj}\le r_a(T^jx)$ eventually. To include any exponential rate, first take a smaller cut parameter $a'<\min(a,c)$ if needed. The disks for $a'$ and $a$ give the same union by taking the contraction rate for $a'$ above $a$, as permitted by the stable manifold theorem for any rate strictly below the absolute value of the weakest negative exponent. Thus the union is precisely the class of $x$. If there are no negative exponents the same argument with arbitrarily small $a'$ gives a singleton.

For two regular base points in one class, any small relatively compact patch of a pullback disk for one tracks the other uniformly exponentially by the triangle inequality. Taking a sufficiently small cut for the other, this patch lies in one of its pullback disks by the radius estimate. The reverse inclusion argument gives equality of dimensions, and the inclusions of patches are smooth in the available regularity since the finite disks are embedded. This proves compatibility of the immersed structures and the claimed tangent at every regular point in the class. Global leaves need only be immersed, as illustrated by irrational stable lines on the torus.

**If embedded submanifolds are required**, we can cut the leaves into disjoint open pieces covering a possibly smaller universally full set. The following details ensure that one choice works simultaneously for all measures.

Fix a smooth embedding $J:M\to\mathbb R^D$ by Whitney's embedding theorem. On a compact manifold it is bi-Lipschitz by local coordinate estimates and compactness. For each probability $\mu$, rational $a>0$ and $n\ge0$, use a cubical grid of mesh $e^{-an}$ in $\mathbb R^D$. Choose its shift Borel measurably in $\mu$ so the boundaries have zero $J_*\mu$-measure and the probability of being within $e^{-an}/(4(n+2)^2)$ of them is at most $D/(n+2)^2$.

Indeed for each coordinate take the law modulo one after dividing by the mesh. Among $K=(n+2)^2$ equal half-open intervals choose the first of least mass, at most $1/K$. In its closed middle half choose a point of zero mass by repeatedly keeping the less massive of the two closed outer thirds, breaking ties to the left. The nested masses tend to zero, and each comparison is Borel since evaluation on a fixed Borel set is Borel in the measure. Use this point as the coordinate shift in mesh units. Its $1/(4K)$-neighborhood lies in the chosen interval apart from possible endpoints (use strict distance). The union bound gives the claim.

Restrict to points with limiting forward empirical probability $\mu_x$. For every rational $a>0$ require $J(T^n x)$ to avoid the corresponding boundaries for $\mu_x$ at every $n$ and to have at least the indicated margin eventually. These are Borel conditions. For each ergodic invariant probability $\mu$, Birkhoff's theorem on a countable dense subset of $C(M)$ gives $\mu_x=\mu$ almost surely. Invariance, the zero boundary masses and the first Borel–Cantelli lemma give all the conditions almost surely. Ergodic decomposition for invariant probabilities on the compact metric system therefore gives universal fullness. Intersect with the regular set and all integer translates of these conditions.

In each class meeting this set choose one such $x$ and one rational cut parameter $a$ as above. The empirical limit is common to the class by uniform continuity of continuous observables. Group points of the class by the sequence of open grid cubes containing their iterates under $J\circ T^n$, omitting boundary hits, and take the intrinsic interiors of these groups. Every retained regular point belongs to such an interior. Indeed on a small patch around it in a pullback disk for $x$, mutual distances at time $n$ are uniformly $O(e^{-bn})$ with $b>a$. This fits inside the eventual margins, and continuity handles the finitely many earlier times. Each nonempty interior is embedded. Fix a point in it. All points of the group track that point uniformly as $O(e^{-an})$ by the cube diameters, hence track $x$ at that rate too. With cut parameter $a/2$ the radius estimate puts the whole group in a single finite pullback disk for $x$, in which its intrinsic interior is open. The resulting pieces are disjoint and have the required tangencies.

### A $C^1$ diffeomorphism with no smooth family on any universally full set

On the smooth two-torus take
$$
A=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
H(u,v)=(u,v+b(u)),\qquad T=HAH^{-1},
$$
where $b$ is $C^1$ and $1$-periodic. The shear and its inverse are $C^1$. Since
$$
D_{Hz}T^n= D_{A^nz}H\, A^n (D_zH)^{-1},
$$
uniform boundedness of both coordinate changes gives the two constant exponents $\log((3\pm\sqrt5)/2)$ and the pushed-forward eigenlines everywhere. Thus $B=M$ satisfies Theorem 10.4. Writing the stable eigenline as $(1,c)\mathbb R$, the prescribed slope at $(u,v)$ is $c+b'(u)$. For instance, take $b$ equal to $|u|^{3/2}$ near zero and cut off smoothly within $(-1/2,1/2)$ before periodization. For $B=M$ any proposed smooth leaf through zero is locally a graph $v=w(u)$ with $w'=c+b'$, so $w(u)=cu+b(u)$ locally, impossible for a $C^2$ graph.

To handle **every** choice of $B$, use instead
$$
 f(u)=\sum_{j\ge1}16^{-j}\sin(2\pi\,1024^j u),\qquad
 b(u)=\int_0^u f(t)\,dt .
$$
Uniform convergence and zero mean give the required periodic $C^1$ function. Both $H$ (translation on each vertical circle) and $A$ (unimodular) preserve area. Hence $B$ must have full area.

We show that disjoint $C^2$ leaves would force $f$ to be $1/2$-Hölder on a set of positive length. Work in a closed coordinate square of positive area inside a larger coordinate chart. Group the points of $B$ in the square by integers $m\ge1$ for which their leaf has a graph patch over $[u-1/m,u+1/m]$ in the chart with $|w'|,|w''|\le m$. These groups cover by nonverticality. Some group's closure has positive area by countable subadditivity, without any measurability assumption on the family.

For two points $(u,v),(u',v')$ of this group let $d$ be their maximum coordinate difference, $0<d<(4m)^{-2}$. Their graphs $w_1,w_2$ are both defined on $[u-\sqrt d,u+\sqrt d]$. They are ordered there. Indeed an intersection forces the same leaf, and then local agreement by injectivity and the graph property, so the coincidence set is both open and closed in the common interval. Choose the sign of $g=\pm(w_1-w_2)$ to make it nonnegative. We have $g(u)\le(1+m)d$ and $|g''|\le2m$. Taylor's inequality at the endpoint in the direction opposite to $g'(u)$ gives
$$
 0\le g(u)-|g'(u)|\sqrt d+md,\qquad
 |f(u)-f(u')|\le (1+2m)\sqrt d+md .
$$
The last $md$ accounts for moving the second slope from $u$ to $u'$. Continuity extends this bound to the closure for the same small distances. Fubini's theorem for that compact set gives a horizontal slice of positive length, proving the asserted bound there (larger distances use boundedness).

But take any Lebesgue density point $u$ belonging to such a slice. On $[u,u+1024^{-j}]$ the $j$th sine traverses one period. On at least a third of the interval its value differs from its value at $u$ by at least $1/2$ (use the opposite sign with magnitude at least $1/2$). For all sufficiently large $j$ choose $u'$ there in the slice by density. Earlier terms change by at most
$$
 2\pi\,1024^{-j}\sum_{k<j}64^k\le (2\pi/63)16^{-j},
$$
and later ones by at most $(2/15)16^{-j}$. Thus $|f(u')-f(u)|\ge 16^{-j}/4$ while $\sqrt{|u'-u|}\le32^{-j}$, a contradiction. This rules out even unrelated disjoint $C^2$ curves satisfying only the requested tangencies. The shear still has $C^1$ leaves, the images of the linear stable lines.

### Why the choice of regular set matters even for smooth maps

Here is a smooth example for which **some** $B$ satisfying all the listed conclusions of Theorem 10.4 admits no such family even of $C^1$ leaves. We construct a point with three contracting directions and force any candidate three-dimensional disk through it to meet points of $B$ with only two.

**Base dynamics.** Use $F=A^k$ on the two-torus for a sufficiently large $k$. We need a smooth function $\beta$ with values in $[1/32,8]$, equal to $8$ near $0$, and a point $z_*$ whose successive values $\beta(F^n z_*)$ are
$$
 \underbrace{1/32,\ldots,1/32}_{L_1},
 \underbrace{8,\ldots,8}_{L_1},
 \underbrace{1/32,\ldots,1/32}_{L_2},
 \underbrace{8,\ldots,8}_{L_2},\ldots
$$
Choose $N_i=2\sum_{j<i}L_j$ and $L_i=3N_i+1$. To realize the sequence, decompose $(1,0)=s+u$ along the stable and unstable eigenlines of $A$. Then $t=s\bmod\mathbb Z^2=-u\bmod\mathbb Z^2$ is nonzero by irrationality of the lines, and $A^n t$ approaches zero exponentially in both time directions. Choose $\beta$ constant as specified near $0$ and equal to $1/32$ near $t$, on disjoint balls. With $\eta_j=1$ for the low entries and $0$ otherwise, set
$$
 z_*=\sum_{j\ge0}\eta_j F^{-j}t .
$$
This converges on the torus. At time $n$ all terms except $j=n$ have total distance from zero bounded by $\sum_{\ell\ne0}d(A^{k\ell}t,0)$, smaller than both radii for large $k$. We also use that every nontrivial unstable segment meets the stable line of $0$ modulo the lattice. Indeed the projections of $\mathbb Z^2$ onto the unstable line along the stable line form a dense subgroup of the line, since the two projected generators have irrational ratio.

**Fiber maps.** Take two more circles of length $10$, with coordinates $x,y$ near $[0,1]$. Put $\delta=10^{-3}$ and define the smooth map
$$
 z'=Fz,\qquad x'=a(x)+p(y),\qquad
 y'=\phi_{h(x')}\big(G_{\beta(z)}(y)\big).
$$
Use the following choices, with all local formulas understood in circle coordinates.

* $a$ is a circle diffeomorphism equal to $x/2$ near $[0,1]$, obtained by cutting off the vector field $-(\log 2)x$ outside a larger chart interval and flowing for time one.
* On $[0,1]$, $p(y)=y$ up to $\delta$, then $\delta\le p(y)\le2\delta$ with $p=2\delta$ from $2\delta$ onward. Also $h(x)=x^2$ near zero, $x^2\le h(x)\le1$ on $[0,1]$, and $h=1$ from $\delta$ to $1$. Smooth cutoffs between the given formulas and smooth periodic extensions suffice.
* $G_b$ is the time-$\log b$ flow of the field $y\chi(y)$ with $\chi=1$ on $[-8\delta,8\delta]$ and supported in $(-1/4,1/4)$. Hence $G_b(y)=by$ for $0\le y\le\delta$ and $G_b$ fixes $[1/4,1]$.
* $\phi_t$ is the flow of a smooth field equal to $1$ on $[0,1/2]$, positive up to $1$ on $[0,1)$ and zero at and immediately beyond $1$. In particular $\phi_1'(1)=1$.

This is a diffeomorphism since one recovers $z$, then $y$ using the known $x'$, then $x$. The fiber square $[0,1]^2$ is forward invariant by the bounds on $x'$ and monotonicity of the flows fixing $1$ (with $G_b(0)=0$). Once $y\ge1/2$ we have $x'=x/2+2\delta$ and $y'=\phi_1(y)$, so $y\to1$. On this region the derivative splits into $DF$, $1/2$, and $\phi_1'(y)$, the latter tending to $1$. Thus by averaging logarithms the four exponents are the two base exponents, $-\log 2$ and $0$, with exactly two negative. The same holds throughout the union $R$ of all integer translates of this region in the square, by transporting the filtration over finitely many iterates.

**An exceptional orbit.** At $P=(z_*,0,0)$ the derivative along the orbit splits into $DF$ and the fiber matrices
$$
 \begin{pmatrix}1/2&1\\0&\beta(F^n z_*)\end{pmatrix}.
$$
Put $P_j=\prod_{\ell=0}^{j-1}2\beta(F^\ell z_*)$, with $P_0=1$. The factors are $1/16$ and $16$ in matched blocks, so $0<P_j\le1$ with infinitely many returns to $1$. The $n$-step image of a fiber vector $(v,w)$ is
$$
 2^{-n}\left(v+2w\sum_{j=0}^{n-1}P_j,\ P_nw\right).
$$
The sum tends to infinity and is at most $n$, so every nonzero fiber vector has exponent $-\log 2$, including when $w=0$. The whole orbit of $P$ therefore has the required forward filtration, with negative space the base stable line plus the fiber plane. Take the invariant universally full regular set above and adjoin $R$ and the orbit of $P$. This is a permissible $B$ in Theorem 10.4. The added sets are invariant Borel sets with constant spectra on each and measurable filtrations by the calculations and finite transport. On overlaps the data agree by uniqueness from the forward limits. The limits are metric independent by compactness.

**Forced intersection.** Start at $(z,x_0,0)$ with $0<x_0<1$. If the orbit never reaches $y\ge1/2$, then $x_{n+1}<\delta$ for every $n$, since otherwise the unit flow time takes any nonnegative input to at least $1/2$. Consequently $y_n<\delta$ by the bound on $p$. The flow is translation until $1/2$, so
$$
 x_n\ge 2^{-n}x_0,\qquad
 y_{n+1}\ge\beta(F^n z)y_n+x_{n+1}^2.
$$
This is impossible for $z$ on the stable line of $0$, since eventually $\beta=8$ and $y_1>0$. It is also impossible for $z=z_*$. At the start of the $i$th high block, $y_{N_i+L_i}\ge 4^{-(N_i+L_i)}x_0^2$, so at its end
$$
 y_{N_i+2L_i}\ge 2^{L_i-2N_i}x_0^2\longrightarrow\infty .
$$
Thus in either case the starting point belongs to $R$.

Now a $C^1$ leaf with the prescribed tangent at $P$ is locally a graph of the unstable base coordinate over the stable base coordinate and $(x,y)$. Fix the stable coordinate at its value at $P$, set $y=0$ and vary $x$ from $0$ to a small positive value. If the base projection stays constant we have $z=z_*$. Otherwise its continuous image contains a nontrivial unstable segment away from $z_*$ and hence a point on the stable line of $0$. Either way the patch meets $R$, where the required tangent dimension is two, contradicting its dimension three.

Thus for smooth dynamics one can choose a universally full regular set for the stable manifold conclusion, but the forward conclusions alone do not justify using an arbitrary prescribed set. Weakening “smooth” to $C^1$ **and** allowing a new set for merely $C^1$ dynamics would be a different assertion. The final references at the locator state no further problem to prove.
