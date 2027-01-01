# §8.3 Further examples and the zero-entropy case

**Label:** §8.3 Further examples and the zero-entropy case

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L16)

For every invariant probability, $0\leq h_\mu(T)\leq h(T)$. At zero topological entropy this forces equality for every invariant probability. Conversely a system without a maximizing probability must have strictly positive finite entropy, since Theorem 8.7(iv) excludes infinite entropy. The symbols $\Gamma$ and $\Lambda$ in the first sentence appear to be corrupted references to $T$ and $X$.

For the minimal example use the [array construction](GTM079-ch08-s03-remark-infinite-minimal.markdown) with $a_j=1$ for every $j$. Its row entropies are at least $c_j\log 2\to\log 2$, but each ergodic entropy is either zero or bounded by some $c_j\log 2<\log 2$ (every tail product has a factor strictly below one). Corollary 8.6.1 gives $h(T)=\log 2$, and Theorem 8.7(iii) excludes a maximizer.

For the manifold assertion we give a $C^1$ example. The differentiability class matters here. The assertion would be false for $C^\infty$ diffeomorphisms by Newhouse's upper semicontinuity theorem and Theorem 8.7(v). We use the standard Margulis–Ruelle inequality for $C^1$ diffeomorphisms of compact manifolds, bounding ergodic entropy by the sum of positive Lyapunov exponents.

On the flat torus of periods $2\pi$ take the time-one map $F$ of
$$
\dot x=f(y),\qquad \dot y=f(x),
$$
where $f$ is smooth, odd, positive on $(0,\pi)$, satisfies $f(\pi-x)=f(x)$, equals $x$ near zero and has $|f'|\le1$, with strict inequality off small neighborhoods of $\pi\mathbb Z$. For instance integrate on $[0,\pi/2]$ a smooth cutoff equal to one near zero and zero near $\pi/2$, then reflect and extend. The field has zero divergence and derivative norm at most one, so $\det DF=1$ and $\|DF\|\le e$. Equality requires the trajectory to remain where $|f'(x)+f'(y)|=2$ throughout the unit interval, by differentiating squared tangent length. Choose the cutoff strictly decreasing through its transition. The equality region for this last scalar bound consists of small closed squares at $A=(0,0)$ and $B=(\pi,\pi)$, where the field is linear. The only full trajectories confined there are the saddles.

There is a connection from $A$ to $B$ along $x=y$ and one back along $x+y=2\pi$ with $x$ increasing from $\pi$ to $2\pi$. At each saddle use orthonormal unstable and stable coordinates $(u,v)$ oriented along the outgoing and incoming rays, respectively, so the local map is $(eu,e^{-1}v)$. We modify $F$ by postcomposition in a tiny disk midway along each connection, where $\|DF(F^{-1}z)\|<e$ for all disk points $z$. The modifications will be area preserving and arbitrarily $C^1$ small, so the norm remains strictly below $e$ there.

Here are details of the transitions. On each connecting trajectory choose a midpoint in the region where both derivatives of $f$ vanish, then go back and forward integer numbers of steps far enough to get points $(a,0)$ and $(0,b)$ well inside the respective linear charts, with $a,b>0$. The transition takes a fixed $q$ steps (constants may differ between connections). Choose the modification disks so these finite segments hit their respective disks only at the midpoint step and avoid the other disk. This persists for small neighborhoods and small modifications by continuity, with the midpoint landing inside a smaller disk. The disks can also be kept away from the local saddle passages. In oriented Euclidean coordinates $(s,t)$ centered at the midpoint the connection is $t=0$. The unmodified first portion maps $(u,0)$ to $(s(u),0)$ with $s(a)=0$, $s'(a)\ne0$. The remaining portion maps this axis to the stable axis, so its output unstable coordinate has nonzero transverse derivative, bounded away from zero nearby.

In the smaller disk apply $(s,t)\mapsto(s,t+w(s))$. Choose disjoint intervals $[1/n,1/n+1/(4n^2)]$ for all sufficiently large $n$. On each put $M_n=\lfloor e^n/n^4\rfloor$ full sine waves of amplitude $K e^{-n}$, using a smooth cutoff in the rescaled interval equal to one on its middle half and zero near the ends. Elsewhere put zero. This is $C^1$ even at zero since the derivatives are $O(K/n^2)$ and the heights are $o(1/n)$. For any fixed $K$ the norm is arbitrarily small by starting late. Realize the shear locally by the time-one Hamiltonian flow of a signed primitive of $w$ vanishing at zero multiplied by a smooth disk cutoff equal to one around the smaller disk. Smallness keeps the trajectories there in the cutoff plateau. This gives the claimed global area-preserving perturbations. Denote the resulting map by $T$.

For clarity, consider at each saddle the outgoing rectangle
$$
|u-a|\le\delta,\qquad |v|\le C e^{-n},
$$
where $C$ exceeds both incoming $b$'s by a positive margin and $\delta>0$ is small. After the modified transition the incoming stable coordinate has modulus below $C$ by continuity. At $u$ corresponding to successive positive and negative peaks in the middle half, the incoming unstable coordinate is on opposite sides of the entire interval
$e^{-n}[a'-\delta,a'+\delta]$, where $a'$ is the next outgoing center. Indeed for $v=0$ its magnitude is at least $c K e^{-n}$ by the transverse derivative bound with some uniform $c>0$, and varying $v$ changes it by at most $D C e^{-n}$ by a uniform derivative bound for small perturbations. Choose $K$ large enough first, then the starting index. Shrink the rectangles in the horizontal direction if necessary before starting the waves, keeping $a+\delta$ inside each linear chart.

Thus there are at least $M_n/4$ separated closed vertical strips per rectangle, using disjoint pairs of opposite peaks as endpoints. Any continuous path crossing horizontally has a subpath in any prescribed strip joining its sides (take the last hit of one side before the first hit of the other). Its transition image has a subpath crossing the indicated incoming interval while remaining in it, by the same argument. During the following $n$ steps the unstable coordinate grows to the next horizontal range and the stable coordinate contracts into $[-Ce^{-n},Ce^{-n}]$. These steps are linear since both endpoint ranges are deep in the charts (choose $C$ small by taking the incoming points sufficiently close to the saddles). Hence the subpath maps across the next rectangle.

Iterating this selection realizes every finite strip itinerary. For fixed $n$ different choices separate at a visit by at least the minimum strip gap. Use half this gap as the separation scale. With $q_A,q_B$ the two transition times, $m$ circuits therefore give at least $(M_n/4)^{2m}$ separated orbits in $m(2n+q_A+q_B)$ steps. Letting $m$ and then $n$ tend to infinity yields $h(T)\ge1$.

Finally the exponents sum to zero by area preservation, and the largest is at most $\int\log\|DT\|\,d\mu$ for an ergodic law by submultiplicativity and Birkhoff's theorem. This is strictly below one unless almost every full orbit stays in the equality region, hence is a saddle orbit, of entropy zero. Margulis–Ruelle thus gives every ergodic entropy strictly below one. As before the variational principle and Theorem 8.7(iii) give entropy one and nonattainment.
