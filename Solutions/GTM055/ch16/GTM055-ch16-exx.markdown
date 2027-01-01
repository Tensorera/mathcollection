# Chapter 16 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L213-L222)

**Status:** Solved

(i) Finite unions and nonzero scalar multiples of compact sets are compact, singletons cover $E$, and continuous functionals are bounded on compact sets. Thus the collection is admissible. Uniform convergence on compacta implies pointwise convergence. Conversely suppose $f_\lambda\in V^0$ converge pointwise to $f$. The limit is linear and bounded by one on $V$, hence continuous and in $V^0$. Given compact $K$ and $\varepsilon>0$, choose an open zero neighborhood $U\subset(\varepsilon/3)V$. Cover $K$ by finitely many translates $x_i+U$. Eventually all $|f_\lambda(x_i)-f(x_i)|<\varepsilon/3$. For $x\in x_i+U$, the two evaluations on $x-x_i$ contribute at most $2\varepsilon/3$, giving uniform convergence. Every equicontinuous family lies in some $V^0$, so the relative topologies agree by the net criterion.

(ii) The set $H=U^0\setminus W'$ is weak-star compact. The closed subsets $H\cap(D\cup M)^0$ indexed by finite $D\subset V$ have empty total intersection by hypothesis. Compactness gives a finite subfamily with empty intersection. Taking the union of its finite sets yields the required $D$ and $(D\cup M\cup U)^0\subset W'$.

First suppose $0\in W$. Take a decreasing base $V_n$ and put $V_0=E$. Starting with $V_0^0=\{0\}\subset W$, apply the preceding result at stage $n$ with $V=V_n$, $U=V_{n+1}$, $M=\bigcup_{j<n}D_j$ and $W'=W\cap V_{n+1}^0$. The inductive hypothesis gives $(M\cup V_n)^0\subset W'$ since $V_n^0\subset V_{n+1}^0$. Obtain finite $D_n\subset V_n$ with $(\bigcup_{j\le n}D_j\cup V_{n+1})^0\subset W$. Set $K=\{0\}\cup\bigcup_{n\ge0}D_n$. The printed hint omits $D_0$ in this union, which the induction needs. Every neighborhood of zero contains all but finitely many of these finite sets, so $K$ is compact by the open-cover criterion. For $f\in K^0$, continuity gives $f\in V_{n+1}^0$ for some $n$. The induction gives $f\in W$. Thus $K^0\subset W$ is a compact-convergence neighborhood of zero.

For $h\in W$, the set $h+V^0$ is equicontinuous, hence contained in some $U^0$. The assumed relative openness on $U^0$ implies relative openness on $h+V^0$. Translating back gives the required hypothesis for $W-h$ on every $V^0$. Applying the zero case proves openness at $h$. The converse follows from (i).

(iii) Closedness on a base of polars implies closedness on every polar by intersecting with a larger base polar. Part (ii) applied to the complement gives compact-convergence closedness of $C$. In a Fréchet space the closed absolutely convex hull of a compact set is compact. Indeed, finite approximation modulo an absolutely convex neighborhood reduces its hull to the hull of a finite set plus that neighborhood, proving total boundedness, and completeness gives compactness of the closure. Uniform convergence on a compact set equals uniform convergence on this hull because their supremum seminorms agree. Mackey–Arens thus makes compact convergence compatible with $(E^*,E)$. Problem R gives weak-star closedness of the convex set $C$. The reverse implication follows from closedness of each polar.

(iv) If $L\cap B_{E^*}$ is weak-star closed then so is $L\cap rB_{E^*}=r(L\cap B_{E^*})$ for every $r>0$. These balls are polars of a norm-neighborhood base in $E$. Apply (iii) to the convex manifold $L$. The converse is intersection of weak-star closed sets.
