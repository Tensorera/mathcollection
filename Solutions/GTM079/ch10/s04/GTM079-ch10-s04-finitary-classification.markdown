# §10.4 Keane–Smorodinsky and Adler–Marcus classification results

**Label:** §10.4 Keane–Smorodinsky and Adler–Marcus classification results

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s04-other-types-of-isomorphism.tex#L6-L8)

A finitary isomorphism is a measure-preserving isomorphism after restriction to conull invariant sets. Pulling back finite partitions preserves all their block probabilities and therefore all entropy rates. Thus equality of entropy is necessary for finitary isomorphism. For Bernoulli shifts this is equality of $-\sum_i p_i\log p_i$, and for stationary finite-state Markov shifts it is equality of $-\sum_{i,j}\pi_iP_{ij}\log P_{ij}$. In the special case of a relabeling matching the symbol probabilities, the coordinatewise relabeling and its inverse are finitary with radius zero. The analogous relabeling works for Markov chains when it matches both stationary distributions and transition matrices.

Here the shifts are two-sided with finite alphabets as in §10.4. Discard symbols of probability zero, which occur nowhere almost surely by countable subadditivity. With $0\log 0=0$, the formulas above follow by taking the entropy of an $n$-block and dividing by $n$. Independence gives $nH(p)$ in the first case. The chain rule and the Markov property give $H(\pi)+ (n-1)\sum_i\pi_i H(P_{i\cdot})$ in the second (Theorem 4.27). The coordinate partition generates in both cases. At entropy zero every positive-weight row is deterministic. Irreducibility gives positive stationary weight at every state and forces a single cycle, and aperiodicity forces its length to be one. The Bernoulli case likewise reduces to a fixed point.

## Constructing the finitary isomorphism

Let the common entropy be $h>0$. We work with irreducible aperiodic finite-state Markov chains throughout. This includes any Bernoulli member of the pair since $P_{ij}=p_j$ is strictly positive on the reduced alphabet and gives the product law. Our goal in each direction is that at almost every input some finite window fixes the output at zero among all inputs in the conull domain. The window may depend on the input. We will first code between sequences with the same marker gaps and then construct such gaps for the two chains. All auxiliary random labels below describe desired **laws**. The coding lemma produces deterministic maps realizing them from the input.

We use the following graph fact for both classifications. In a finite strongly connected graph of period one, at any vertex the return lengths have gcd one, hence some finite subset already has gcd one. Their nonnegative sums include all sufficiently large integers. Indeed modulo any one chosen length the other lengths generate all residues even under addition alone, since inverses in a finite group are positive multiples. Fix a sum for each residue and add copies of the chosen length. Concatenating these loops with paths to and from the vertex proves existence of paths of every sufficiently large length between every pair, uniformly by finiteness. This is primitivity, applied also to the positive-transition graph of a chain.

### Records between markers

A record consists of a length $L\ge1$ and a label from a finite set depending on $L$. Use two-sided i.i.d. records, with $m=E L<\infty$. To place them on the ordinary time axis use the stationary tower law
$$
\frac1m\,d\mathbb P(\omega)\,\#(du),\qquad 0\le u<L_0(\omega),
$$
where $\mathbb P$ is the product law of the records and $u$ is the position of the origin in record zero. Time advances through a record and shifts the record sequence once at its end. The displayed law is invariant by summing over $u$. Mark the starts. In ordinary coordinates one can read any finite stretch of complete records by finding finitely many starts on either side, with the record data stored at the starts. Conversely one can expand a record into its specified finite word. We use such changes of representation only when the boundaries and data can be recovered by finite searches almost surely.

We use $H(\text{record})/m$ as a numerical ratio. Two facts about it will be useful.

* Suppose a flag is part of each i.i.d. record and has probability $\alpha>0$ of being set. Group from a flagged start up to but excluding the next flagged start, keeping the entire list. The new records are i.i.d. as seen from a flagged start. Indeed, conditional on a flag at zero, the list has one flagged record and a geometric number of unflagged ones. The probability of any specified such list is the product of the original record probabilities, since the initial conditioning cancels the final flag probability. The same cancellation for consecutive lists straddling zero proves the two-sided assertion. Summing lengths or negative log probabilities gives respectively $m/\alpha$ and $H(\text{record})/\alpha$ in expectation, since there is one flagged term and on average $(1-\alpha)/\alpha$ unflagged terms with their respective conditional laws. The stationary representation is the new tower law, by partitioning according to the offset from the last flagged start and using stationarity (flagged starts have intensity $\alpha/m$). Grouping and unpacking are finitary inverses and each total length still admits only finitely many lists.
* For a fixed length law, equality of the ratios for two record laws of finite entropy means equality of their mean conditional label entropies, by the chain rule. We now show how to exchange the labels finitarily.

### Coding lemma for a common length sequence

Suppose the common length distribution has unbounded support. Under the product laws in record time, write $G=(L_i)_{i\in\mathbb Z}$ and let the labels on the two sides be $X_i,Y_i$. Given $G$, each side separately has independent coordinates with laws $p_{L_i},q_{L_i}$ respectively. Assume
$$
E H(p_{L_0})=E H(q_{L_0})=s<\infty .
$$
There is a finitary isomorphism fixing $G$. Since it preserves lengths it lifts to the stationary towers by keeping $u$, directly by the tower formula. For $s=0$ both labels are functions of the length almost surely. Take $s>0$.

We build successive couplings given $G$. At each level cut just before indices $i$ with $L_i\ge K$, initially $K=1$, then increase the integer threshold. Each fixed threshold gives finite blocks almost surely in both directions by independence. In each block use a coupling of the two product laws there, determined by the finite length word; use independent couplings across blocks. Begin with independent sides. Require that every positive-probability pair on a new block restrict to a positive-probability pair on each old block. Thus if an input block forces an opposite label (all its possible partners agree there), the decision persists, in either direction.

Keep the last index of every block in reserve, with its two labels independent of each other and of the rest of the block given $G$. This holds initially. The point of reserving the last index is that its selection depends on the **next** length, so the reserved labels still supply their full mean information per selected index. For fixed old threshold $K$ put $\rho=\Pr(L_0\ge K)>0$. We show that for any $\eta>0$ a sufficiently large new threshold $K'>K$ makes the probability that $X$ fails to force $Y_0$ at most $\rho+\eta$. We can interchange the two sides.

**One step.** In a new block $[l,r)$ of $n=r-l$ record indices, keep $r-1$ in reserve. Let $S$ consist of all other old reserved indices in this block. Draw $X_S$ with its product law. Draw $Y_S$ separately at the end independently of everything else, which is allowed precisely because these indices had been reserved. Process the nonempty old blocks with their last indices removed, in order. Call each such part $B$, and let $D$ be the union of the previously processed parts in this new block. The old coupling on $B$ is its marginal after removing the reserved coordinate.

Work conditionally on $G$. Draw $X_B$ independently of the past with its product law. For fixed values of $Y_D$ and $X_B$, couple the following two distributions by laying out their positive atoms as consecutive half-open intervals in $[0,1)$ of lengths equal to their masses, in fixed orders using only relative positions and label orders. Use intersection lengths as joint probabilities.

1. The current law of $X_{S\cup D}$ given $Y_D$.
2. The old law of $Y_B$ given $X_B$.

With the past already drawn, sample the second variable conditionally on the realized first atom, using the intersection lengths divided by that atom's mass. The first law is correct because the fresh $X_B$ is independent of the past. Averaging over the first variable gives the old conditional law, and averaging also over $X_B$ gives the product $Y_B$ law independently of $Y_D$. Thus the step preserves both product marginals. Every pair respects all old supports, by the independence at reserved indices. All choices use only the finite block data.

**Estimate.** For an index set $J$ write
$$
I_X(J)=-\sum_{i\in J}\log p_{L_i}(X_i),
\qquad I_Y(J)=-\sum_{i\in J}\log q_{L_i}(Y_i),
$$
using natural logs and omitting null outcomes. In the new block containing zero, with probability tending to one as $K'\to\infty$, simultaneously at all steps,
$$
I_X(S\cup D)-I_Y(D)\ge cn,\qquad I_Y(B)\le cn/2,
\qquad c=\rho s/2.
$$
Here are details for the random endpoints. On either marginal the information per index has mean $s$. Its product with the old reserve indicator $\mathbf1_{\{L_{i+1}\ge K\}}$ has mean $\rho s$ by independence. The two-sided strong law applies to each sequence (split into even and odd indices for the products). Thus on **every** subinterval of $[l,r)$ the sum differs from its mean per index times the subinterval length by $o(n)$ uniformly. Indeed the maximum absolute centered partial sum out to distance $n$ on either side of zero is $o(n)$, and $n\to\infty$ almost surely since the new boundaries escape every finite interval. The same applies to the indicators themselves. In particular each old part $B$ has length $o(n)$ uniformly since it contains no old reserve, and removing the single index $r-1$ costs $o(n)$ information. Hence $I_X(S)=\rho sn+o(n)$, and on $D$, a prefix with old reserves removed, both sums equal $(1-\rho)s$ times the prefix length up to $o(n)$. These marginal estimates imply the simultaneous probability assertion by a union bound even though the coupling varies.

In the interval construction call a first atom split if it meets two or more second atoms in positive length. For the realized first atom, its mass given $G,Y_D,X_B$ is at most
$$
\frac{\Pr(X_{S\cup D}=x_{S\cup D}\mid G)}{\Pr(Y_D=y_D\mid G)}
=\exp(-I_X(S\cup D)+I_Y(D)).
$$
For fixed $G,Y_D,X_B$ at most $e^{cn/2}$ second outcomes have $I_Y(B)\le cn/2$, by counting with the product $Y_B$ probabilities given $G$. Each of their intervals touches at most two split first atoms in positive length, one at each end. Thus the probability of a split at this step with both displayed information bounds satisfied is at most $2e^{-cn/2}$ conditionally on these fixed data. Summing over the steps given $G$ costs at most $2ne^{-cn/2}$, which tends to zero also in expectation. Together with the information estimates this makes the probability of any split along the sampled history tend to zero.

Without a split, the input forces all processed outputs by induction, since the preceding $Y_D$ is then known from the input and the realized first interval selects just one second outcome. The probability that zero was an old reserve is $\rho$. This proves the claimed bound.

**Passage to a code.** Alternate directions, taking $\eta=2^{-k}$ at step $k$ and increasing the thresholds strictly. Then $\rho\to0$. For each direction the event that a label is forced depends only on that side and $G$, and increases with the level on the marginal supports. Indeed any later partner restricts to an earlier partner. Thus almost surely all indices are eventually decided, by the bounds along the corresponding subsequence and countable intersection. Reading the first decision gives a shift-commuting finitary map, since a finite search finds both block boundaries at any fixed level.

For clarity, take the joining at level $k$ by drawing $G$ and using the stated independent block couplings. On any fixed finite set of indices the eventual forward map agrees with the sampled $Y$ with probability tending to one, and the backward map agrees with the sampled $X$ in the same sense. Hence the law of $(G,X,\text{forward}(G,X))$ and the law of $(G,\text{backward}(G,Y),Y)$ agree on every cylinder, as both are limits there of the same joinings. This proves measure preservation and inversion almost surely and finishes the lemma.

### Producing a common length law

We apply the following construction separately to each chain, coordinating two parameters at the end.

**First returns.** Pass to the chain of overlapping allowed words of a fixed length, a finite-window conjugacy with inverse reading the first symbol. This chain is again primitive (all sufficiently high powers of its transition matrix are positive), since the original finite irreducible aperiodic chain admits all sufficiently long connections. Choose as a state $a$ a very rare word. Indeed some state has two positive outgoing choices. Repeating a simple return loop beginning with one of them gives words of probability tending to zero, since the product around the loop is less than one. A simple return loop beginning with the other choice avoids that first edge, so arbitrarily long stretches without the word have positive probability.

Take visits to $a$ as starts and record the first-return path up to the next visit, of length $L$ transitions, counting the final $a$ as implicit. Its label specifies the path of that length. Conditional on a start at zero these are two-sided i.i.d. records, by the Markov product formula for any finite concatenation from $a$ to $a$ through prescribed returns (the initial stationary weight cancels). Returns have exponential tails since from every state there is a uniform positive chance of hitting $a$ within a fixed positive number of steps. Stationarity gives visits unbounded in both directions and the tower law by partitioning according to the most recent visit. In particular $m=E L$ is the reciprocal stationary weight of $a$, and the law of $L$ has unbounded support by the avoiding stretches above.

More explicitly, if the stationary weight of $a$ is $\pi_a$ and the conditional record law at a start is $\mathbb P$, then the probability of offset $u$ and record configuration in $C$ is $\pi_a\mathbb P(C\cap\{L_0>u\})$ by shifting the start to zero. Summing over $u\ge0$ with $C$ the whole space gives $\pi_a m=1$. The record probability is the product of the path transition probabilities. Summing negative log transition probabilities over the record and using the tower law gives
$$
H(\text{record})=mh,
$$
since the stationary expected negative log transition probability is the entropy of the recoded chain. For any positive integer variable of mean $m>1$, comparison with the geometric law of parameter $1/m$ by Gibbs' inequality gives
$$
H(L)\le \log m-(m-1)\log(1-1/m)\le \log m+1.
$$
Choose the word so rare that $H(L)+\log 2<mh$. Replace the path labels by an independent fair flag and an independent finite label of entropy $mh-H(L)-\log 2$. Any specified nonnegative finite entropy is available by continuity along the segment from a point mass to a uniform law on sufficiently many points. This replacement is finitarily invertible by the coding lemma. Group at the flagged starts. Denote the new length by $T$ and its mean by $b=2m$. The grouped record has entropy $bh$, and $H(T)<bh$ by the same geometric bound (we may take $m$ arbitrarily large).

**A uniform lower bound.** Choose a single integer $M\ge2$ large enough for both recoded transition matrices $Q$ to have $Q^M$ strictly positive. On either side,
$$
\Pr(T=n)\ \ge\ d\,\Pr(T>n-M)\quad(n\ge M),\qquad
d=2^{-M}\min_i (Q^M)_{ia}>0 .
$$
Indeed the length law after the independent flags is that of the next flagged visit in the original recoded chain, starting at a flagged visit. For computing this law we may attach independent fair coins at every time and use them only at visits. Given survival and the history through $n-M$, require the next $M-1$ coins to fail, the last to succeed and the chain to end at $a$. This also shows that $T$ has unbounded support.

**Second grouping.** Use the same $\epsilon>0$ for both chains, smaller than both lower bounds $d$. For a record of length $n$ prescribe a new binary flag $J$ by the joint masses
$$
\Pr(T=n,J=1)=
\begin{cases}
0 & n<M,\\
\epsilon\,\Pr(T>n-M)&n\ge M .
\end{cases}
$$
These are feasible by the bound. Their sum is $\epsilon b$. Choose $\epsilon$ small enough that on each side $0<\epsilon b<1$ and $H(T,J)<bh$, possible since $H(J\mid T)\le H(J)\to0$. Use as new labels $J$ and an independent finite variable of entropy $bh-H(T,J)$. Again the coding lemma justifies the replacement, now at fixed $T$. Group at starts with $J=1$.

To check the resulting length law let $F(z)=E z^T$ and $D(z)=E[z^T\mathbf1_{\{J=1\}}]$. For $0\le z<1$,
$$
D(z)=\epsilon z^M\frac{1-F(z)}{1-z}.
$$
Summing over the initial flagged record and the following unflagged records, with the conditioning and terminating flag probabilities cancelling as above, the grouped length has generating function
$$
\sum_{k\ge0}D(z)(F(z)-D(z))^k
=\frac{D(z)}{1-F(z)+D(z)}
=\frac{\epsilon z^M}{1-z+\epsilon z^M}.
$$
Thus the two final length laws coincide by uniqueness of power series. They have unbounded support already from the possible initial flagged lengths. Both mean lengths are $1/\epsilon$ and both record entropies are $h/\epsilon$. Apply the coding lemma once more between these final records, then undo the constructions on the second side.

All changes commute with ordinary time on the towers. Intersect the conull domains over all translates and the required pullbacks under the finitely many maps and inverses (§2.2). A finite output block needs only the union of finitely many translated windows at each point, and a finite composition retains this property. We have obtained relative continuity in both directions and hence the requested finitary isomorphism.

## Almost topological conjugacy

For the topological assertion use the usual common extension formulation of almost topological conjugacy. An irreducible shift of finite type $Z$ maps by continuous shift-commuting surjections onto both shifts, with unique preimages for doubly transitive points (every allowed word occurs arbitrarily far in both directions). Here is why this condition forces entropy equality. For either map $q:Z\to X$, compactness gives a uniform finite coding radius. Recoding $Z$ by overlapping blocks of sufficient length makes it a one-step shift with $q$ a symbol map. The recoding is conjugate by reading the central symbol.

There cannot be two distinct allowed words of the same length in $Z$ with identical endpoints and identical images. Indeed, extend one word to a doubly transitive point by concatenating enumerations of all words repeatedly on both sides with connecting paths supplied by irreducibility. Its image is doubly transitive by surjectivity. Substituting the other word preserves admissibility and the entire image, contradicting uniqueness. Thus if the recoded alphabet has size $d$, the length-$n$ word counts satisfy

$$N_X(n)\le N_Z(n)\le d^2 N_X(n).$$

Taking logarithms and dividing by $n$ gives equal topological entropies for both targets, by the word growth formula (the coordinate cylinders generate and their finite joins refine every open cover by compactness, allowing a fixed number of extra coordinates at each end). For adjacency matrix $A$ the count is $\mathbf 1^t A^{n-1}\mathbf 1$, with exponential growth rate $\lambda_A$ by Perron–Frobenius, so the test is equality of Perron roots. At entropy zero each graph must be a cycle, since two outgoing choices give two return loops starting differently, which can be repeated to equal lengths and concatenated freely. Thus again both shifts are singletons.

### A common primitive graph

Conversely let $A,B$ be the two primitive adjacency matrices with equal Perron root $\lambda>1$. Regard each shift as the edge shift of its graph, by recording each successive pair of vertices as an edge. This is a conjugacy since the matrices are zero-one. We first construct a primitive finite graph $E$ with edge maps to the two graphs. The map to $A$ will lift each incoming edge uniquely at any specified vertex above its terminal vertex (left resolving with all incoming edges covered). The map to $B$ will have the corresponding outgoing property.

There is a strictly positive integer matrix $C$ with
$$
AC=CB.
$$
Indeed the outer product of a positive right Perron vector of $A$ and a positive left Perron row of $B$ is a strictly positive real solution. The homogeneous linear system has a rational basis for its real solution space by elimination. Approximate the coefficients in that basis by rationals, preserving strict positivity, and clear denominators. We may multiply $C$ by any positive integer.

Use $C_{ij}$ distinct vertices of type $(i,j)$. For every $i,j'$ match bijectively the two lists
$$
\begin{aligned}
& (a,v'),\quad a:i\to i'\text{ in }A,\quad v'\text{ of type }(i',j'),\\
& (v,b),\quad v\text{ of type }(i,j),\quad b:j\to j'\text{ in }B .
\end{aligned}
$$
Their sizes are $(AC)_{ij'}$ and $(CB)_{ij'}$. A match gives an edge $v\to v'$ projecting to $a,b$. The two lifting properties follow directly.

We can prescribe a primitive component. Choose $i_*$ with two incoming edges in $A$ and $j_*$ with two outgoing edges in $B$. Such choices exist by strong connectivity and positive entropy. For two sufficiently large consecutive lengths $N,N+1$ take closed walks at $i_*$ in $A$ ending with different incoming edges and closed walks at $j_*$ in $B$ beginning with different outgoing edges. Primitivity supplies the remaining paths of lengths $N-1,N$. Pair walks of equal length step by step at a common base vertex of type $(i_*,j_*)$, using distinct fresh vertices of the required types at all internal positions of both walks, possible after scaling $C$. Prescribe these matches first. Only the base vertex repeats, and the different last $A$ edges and first $B$ edges prevent any list entry from being used twice. Complete the bijections arbitrarily.

In fact no edge runs between distinct strongly connected components. If $R$ is the resulting adjacency matrix counting edges, the positive right Perron vector of $B$ pulled back by the second coordinate gives $Rw=\lambda w$ by outgoing lifting. Likewise incoming lifting gives $u^tR=\lambda u^t$ with $u>0$ from $A$. Assign each edge $v\to v'$ weight $u_v w_{v'}$. Incoming and outgoing totals agree at every vertex. A source component therefore has no outgoing edges either, and removal of successive source components proves the assertion. Take $E$ to be the component containing the prescribed walks. It retains both lifting properties and has period one by the consecutive lengths. Its vertex projections are onto, by following incoming paths in $A$ or outgoing paths in $B$ and using strong connectivity.

### Making lifts unique

We give the modification for the outgoing map $p:E\to B$. It applies independently to the incoming map after reversing all arrows and the direction of time. Only the codes change, so the common domain remains the edge shift of $E$.

Choose an edge $e:u\to v$ in $B$ and a nonempty loop $D$ at $v$ avoiding $e$. For this take a vertex $v$ with two incoming edges and use a simple return loop ending with the other edge. Choose a vertex $w$ of $E$ above $u$. By primitivity there is a single $k\ge1$ such that from every vertex $s$ over $v$ there is a length-$k$ path to $w$. Let $\mathcal W$ be all length-$k$ paths from $v$ to $u$ in $B$. For each $s$, projection bijects the length-$k$ paths starting at $s$ and ending over $u$ with $\mathcal W$, by unique outgoing lifting. Choose a new bijection for each $s$ which assigns the **same** word $W_*\in\mathcal W$ to one of the paths from $s$ to $w$.

Let $M=eD^a$ with $a$ so large that $|M|>k$. No two occurrences of $M$ overlap, since $e$ occurs only at its start. In the original projected sequence replace every length-$k$ gap between two copies of $M$ by the word assigned by the new bijection to the actual path in $E$ across that gap. Leave all other edges as projected. This is a continuous shift-commuting code, since the test and replacement have bounded range and endpoints are preserved. The markers $M$ are unchanged and no new one can appear. A new occurrence meeting a changed gap would have to overlap one of its bounding markers because the gap is shorter than $M$. Thus the modified gaps are recognizable in the output.

In any proposed output, parse those gaps as single units and every other edge individually. Given a starting vertex above the initial vertex of a unit, the preimage path across it is unique by the appropriate bijection or ordinary outgoing lifting. For a gap $W_*$ the final vertex is always $w$. The word $MW_*M$ is allowed, and every doubly transitive output contains it arbitrarily far to the left. Starting at the end of any such gap with vertex $w$ and lifting forward therefore gives consistent paths, since each later such gap again ends at $w$. These paths define a unique full lift. To verify it, the ordinary projection of this lift differs from the proposed output only inside the designated gaps. The same nonoverlap argument preserves exactly the markers in this reverse change, so the code indeed gives the proposed output. The image is compact and contains the dense set of doubly transitive points, hence is the whole shift. Even on exceptional outputs there are at most $|V(E)|$ lifts, since any larger finite family of distinct lifts would differ pairwise on some common finite interval and so require distinct vertices at a unit boundary to its left.

Time reversal gives the corresponding conclusion for $A$, using occurrences arbitrarily far to the right. The two codes from the same irreducible shift of finite type now satisfy the stated common extension condition. This proves sufficiency and completes both classifications.
