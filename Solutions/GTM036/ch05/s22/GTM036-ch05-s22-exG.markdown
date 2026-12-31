# GTM036 · 22G

- **Statement:** [ch05-ex07-problems.tex · 22G](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex07-problems.tex)
- **Status:** Solved

Weights meeting the hypotheses exist, for example $j+1$ when $i\le n$ and $3/4$ otherwise. Order the tail sets toward smaller sets, taking coordinatewise maxima of thresholds for common refinements.

(a) Fix $n$. Eventually $i_0>n$ and $\omega_n(i_0,k_{i_0})\le1$. Indeed choose a threshold in every row beyond $n$ after which this holds, then refine that tail set. Thus for $y$ in the $n$th dual stage the eventual bound on $\vert y(x_B)\vert$ is its stage norm $\sup\vert y(i,j)\vert/\omega_n(i,j)$. A universal subnet exists by extending the tail filter to an ultrafilter and indexing choices by its members and original tails. Every scalar image converges since it is eventually in a compact disk and universal. Limits give a linear $\phi$ bounded by the stage norm on each stage, hence inductive-continuous. It is strongly bounded as a functional since any strongly bounded set is pointwise bounded and hence equicontinuous by barrelledness of the Fréchet primal (verified below), thus contained in a multiple of one stage ball by directedness.

(b) A strong neighborhood contains the polar of a bounded set $D$ by combining finitely many tests. For each $n$ choose $e_n>0$ with $D\subset e_n^{-1}S_n$ by boundedness. Each $e_n S_n^\circ$ lies in that polar, hence so does the weak-star closed convex hull.

(c) The diagonal row growth gives the stated thresholds. The tail indicator $y$ belongs to the first dual stage since weights exceed half. Its row pieces satisfy $\vert y_n\vert\le2^{-n}e_n\omega_n$ and hence their partial sums are convex combinations of members of the union with unused weight at zero. They converge weak-star by absolute summability of each primal vector against $y$. Thus $y\in V$. Refining the set with these thresholds forces the selected column in each selected row to be at least its threshold, hence the net is eventually one on $y$. Thus $\phi(y)=1$.

(d) By 22F positive weights and countably many tests give a complete metrizable locally convex space, hence Fréchet and barrelled by Baire. By (b,c) no strong neighborhood forces $\vert\phi\vert<1$, despite boundedness in (a). Thus the strong topology is not bound, and 22.15 excludes evaluability and barrelledness. The projective embedding into the product of the weighted Banach stages is closed by compatibility. The product strong dual is a locally convex sum of Banach duals by 18.10, hence bound by 19A. Restriction is onto by Hahn–Banach with kernel the annihilator. Its quotient topology is bound by 19A, so differs from the strong topology. Also the inductive dual topology differs by (a,c), verifying both failures.
