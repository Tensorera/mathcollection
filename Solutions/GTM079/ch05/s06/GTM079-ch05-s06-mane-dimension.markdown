# §5.6 — Mañé’s dimension assertions

**Label:** §5.6 — Mañé’s dimension assertions

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L254)

The finite-dimensional conclusion follows using Fathi's adapted metric theorem for expansive homeomorphisms of compact metric spaces. This external theorem supplies a compatible metric $\rho$, a number $\lambda>1$ and a threshold $b>0$ such that

$\max\{\rho(Tx,Ty),\rho(T^{-1}x,T^{-1}y)\}\ge\min\{\lambda\rho(x,y),b\}$.

Choose a finite cover of $r$ sets of $\rho$-diameter at most $a<b$. If two points have corresponding images in common cover members for times $-n$ through $n$, their distances throughout this window are at most $a$. The metric inequality applied at interior times bounds distances on the window shortened at both ends by $a/\lambda$. Iterating gives initial distance at most $a\lambda^{-n}$. Thus $X$ has a cover by at most $r^{2n+1}$ sets of diameter at most $a\lambda^{-n}$. Its Hausdorff dimension is at most $2\log r/\log\lambda$, by summing diameter powers for larger exponents. The standard inequality between covering and Hausdorff dimensions gives finite covering dimension.

Let $M$ be a nonempty minimal set. We prove it is totally disconnected. We use the compact Hausdorff fact that a component is the intersection of its clopen neighborhoods. In particular, in a continuum (a compact connected set) the component of a point in its relative closed ball of radius $s$ meets the sphere if the continuum extends outside the ball. Otherwise compactness of the sphere gives a clopen neighborhood in the ball missing the sphere, hence clopen in the continuum, a contradiction. Thus we can cut out a subcontinuum of diameter between $s$ and $2s$ around such a point.

Suppose $M$ contains a nondegenerate continuum. Cut out nondegenerate continua of diameters tending to zero. Fix $0<c<b$ smaller than an expansive constant for $\rho$. For each sufficiently small continuum take an integer of least absolute value at which its image has diameter $>c$, possible by expansiveness. These absolute values tend to infinity by uniform continuity of each fixed iterate. Passing to a subsequence and writing $F=T$ or $T^{-1}$, the times are positive for $F$. By compactness of the hyperspace of nonempty compact subsets of $M$ in Hausdorff distance, the images at these times have a convergent subsequence. Its limit $K$ is connected (a separation would separate nearby sets), has diameter at least $c$, and satisfies $\operatorname{diam} F^{-j}K\le c$ for every $j\ge1$ by continuity.

Choose $0<s<c/8$ so small that sets of diameter at most $2s$ have $F$-images of diameter $<c$. Start with a subcontinuum of $K$ of diameter in $[s,2s]$. For any such starting set $C$ with all past diameters at most $c$, write $a_i=\operatorname{diam} F^i C$. The adapted inequality applied to a diameter pair gives
$$
\max(a_{i-1},a_{i+1})\ge\min(\lambda a_i,b).
$$
Whenever $0<a_i\le c$ and all earlier diameters are at most $c$, the larger bound cannot be met by $a_{i-1}$, since iterating backwards would force a diameter above $c$. Hence the first time $m$ with $a_m>c$ satisfies $1\le m\le N$ for a fixed integer $N$ with $\lambda^N s>c$.

At that time cut out two subcontinua around a diameter pair using radius $s$. They are separated by at least $c-2s$, and each has diameter in $[s,2s]$ and all past diameters at most $c$. Repeat to form a binary tree. Record each node at its cumulative time $t$ (root time zero), pulling its set back by $F^{-t}$ to obtain nested compact sets along branches. The two children have the same time $t+m$.

Fix $p\in M$. Choose an integer $L$ with $N(3/2)^{1-L}\le1/2$. By uniform continuity of the iterates with exponents between $-LN$ and $LN$, choose a relative open ball $B$ about $p$ whose images under all these iterates have diameter $<c-2s$. For each node at time $t$ and each integer $u\in[t,t+m)$, forbid every descendant $L$ levels below whose pulled-back set meets $F^{-u}B$. At most one is forbidden per $u$. Indeed two such descendants split at siblings at a time $v$ within $LN$ of $u$, so $F^{v-u}B$ would meet both separated sibling sets.

Let $q_n$ count depth-$n$ paths avoiding all prohibitions so far. Then $q_n=2^n$ for $n<L$ and
$$
q_n\ge 2q_{n-1}-Nq_{n-L}\quad(n\ge L).
$$
Only surviving ancestors can contribute new exclusions. Induction gives $q_n\ge(3/2)q_{n-1}$ for $n\ge1$ by the choice of $L$. Finite branching therefore gives an infinite surviving branch. A point in its nested intersection avoids $B$ at every nonnegative time under $F$, since the successive intervals cover all such times. This contradicts forward minimality of $F$ (§5.4, Remark (2)).

Thus components of $M$ are singletons. The clopen neighborhood characterization and compactness of the complement of any open neighborhood give a clopen basis. Every finite open cover then has a finite clopen refinement, made disjoint by subtracting earlier members, proving covering dimension zero. As usual minimal sets are taken nonempty. If Definition 5.2 is read vacuously to include the empty set, its dimension under the convention $\dim\varnothing=-1$ is only bounded above by zero.
