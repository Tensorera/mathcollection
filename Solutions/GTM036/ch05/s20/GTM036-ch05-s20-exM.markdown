# GTM036 · 20M

- **Statement:** [ch05-ex05-problems.tex · 20M](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex05-problems.tex)
- **Status:** Solved

The index list must run through $2n+1$ for the displayed test to be defined. Write $J(x)$ for the supremum of the Euclidean lengths of the listed differences and terminal coordinate, **also allowing the singleton test** $\vert x_j\vert$ ($n=0$). For null sequences this adds nothing since one can pair $j$ with a far later index and append a still later terminal index. For the bidual it matters, as explained below.

(a) Supremum of these seminorms gives a norm since it dominates the supremum norm. Completeness follows because a Cauchy sequence converges uniformly to a null sequence and every finite test of the differences passes to that limit with the same Cauchy bound. Each $e_j$ scores at most one, with equality on its coordinate. Prefix truncations $P_N$ are contractions. In a test crossing the cutoff the first unmatched retained coordinate becomes a terminal coordinate. If only complete pairs remain, append a later terminal coordinate of the original vector, which can only increase the score.

The supremum of sums of squared differences of ordered pairs entirely beyond $N$ tends to zero. Otherwise one could concatenate arbitrarily many finite disjoint successive lists each contributing a fixed positive amount, contradicting finiteness after appending a terminal index. In a test of the tail vector there can also be one pair crossing into the tail and one terminal term, each contributing at most the squared supremum of the tail. These tend to zero, proving norm convergence.

(b) The singleton test and $e_j$ give $\|f_j\|=1$. Put $\eta_j=f(e_j)$. Failure of $\|f-fP_N\|\to0$ yields successive finite interval blocks $u_k$ of norm one with $\Re f(u_k)>d>0$. Indeed choose a unit-ball witness at an arbitrarily late failing cutoff, take its tail of norm at most two, approximate by a finite truncation by (a), normalize and rotate. Start the next block beyond the last.

For a finite sum of successive blocks $v_k$,
```math
J\left(\sum v_k\right)^2\le 6\sum J(v_k)^2.
```
Within each block the complete internal pairs contribute at most its squared norm. At most two crossing pairs use endpoints there, charged at most twice each squared coordinate by $\vert a-b\vert^2\le2(\vert a\vert^2+\vert b\vert^2)$. The terminal coordinate costs at most one more squared norm. Thus $\sum u_k/k$ converges by completeness but its functional values have divergent real partial sums. This contradiction gives norm convergence of $fP_N=\sum_{j\le N}\eta_j f_j$ and evaluation gives the scalar formula.

(c) For any scalar sequence $a$,
```math
J(a)=\sup_N J(P_Na)
```
by the truncation argument and eventual capture of every test. For $a_j=z(f_j)$, testing $P_Na$ against a unit functional $f$ gives $z(fP_N)$, bounded by $\|z\|$. Thus $J(a)\le\|z\|$ by Hahn–Banach. Conversely $fP_N\to f$ gives $\vert z(f)\vert\le J(a)\|f\|$. Moreover every finite-$J$ sequence occurs since $f\mapsto\lim_N f(P_Na)$ exists on the dense coordinate span and then everywhere by the uniform bound $J(a)$. This proves the corrected isometry. If only $n\ge1$ is allowed in the printed bidual formula, $(2,1,1,\ldots)$ scores $\sqrt2$ there but has bidual norm two, so literal equality fails.

(d) The coordinates must be Cauchy, since otherwise successive pairs with a fixed positive difference would give unbounded tests. Let $a_0'$ be their limit. The constant one sequence has $J=1$, hence gives $e_0$ by (c). Subtracting $a_0'e_0$ leaves a null finite-$J$ sequence, exactly an original vector by (a), with expansion coefficients $a_j'=a_j-a_0'$. The limit functional is onto the scalar field with kernel the canonical image, proving codimension one.

(e) Read the primed sequence in the proposed new norm as starting at index zero, so that its first entry is the limit. If zero is omitted the displayed expression annihilates $e_0$ and is not a norm. The map
```math
a\longmapsto (a_0',a_1',a_2',\ldots)
```
is a linear bijection onto $E$ by (d), with inverse adding the first entry to every remaining entry. Prepending zero to a null sequence increases $J$ by at most a factor $\sqrt2$ since only one initial crossing pair can be added, and deleting the first coordinate cannot increase $J$. Also $\vert a_0'\vert\le J(a)$ and $J(a-a_0'e_0)\le2J(a)$. These bounds and triangle inequality give boundedness of the map and its inverse. Its pulled-back norm is therefore equivalent, and the original bidual tests in primed variables have unchanged pair differences and terminal term $a_j'+a_0'$ as intended, with the singleton qualification in (c).
