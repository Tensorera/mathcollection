# Theorem 4.29 (i)–(iii)

**Label:** Theorem 4.29 (i)–(iii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L56-L68) · [General factor definition](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L56-L68)

**Scope.** We work with measure-preserving roots and, for the closure assertions, automorphisms of Lebesgue probability spaces as in Definition 4.12. We use the two-sided shift indexed by $\mathbb Z$ as specified by the shift formula and examples in §4.9. Part (ii) is false for the full scope of Definition 2.6. We prove its automorphism version and give a counterexample below. For (iii) we also distinguish invertibility modulo zero from pointwise invertibility.

**Approximation criterion.** Let $S$ be an ergodic automorphism of a Lebesgue probability space. For a finite-valued observable $f$, its name is $(f\circ S^i)_{i\in\mathbb Z}$. For stationary processes on the same finite alphabet, $\bar d$ is the infimum of the probability of a time-zero mismatch over stationary couplings. We can glue such couplings over a common process by conditional independence given its entire name. Regular conditional laws exist on the standard Borel sequence spaces and are equivariant almost surely by uniqueness. In particular $\bar d$ satisfies the triangle inequality.

We prove that $S$ is Bernoulli if **every finite-alphabet name** can be approximated arbitrarily closely in $\bar d$ by a finite sliding-block function of a finite-alphabet iid process. A sliding-block function uses the same rule at each site on a window of some fixed radius $r$. The property includes finite vectors of observables by treating each vector as one label.

Conversely, on a Bernoulli system any finite observable can be approximated in probability by one depending on finitely many independent coordinates. Approximate its cells by the generating algebra of finite unions of rectangular cylinders, breaking ties in label order and using a default label if necessary. Only finitely many base sets occur, so the input symbols can be finitely quantized. This works through a measure-algebra conjugacy, since all finite joint name probabilities are measures of intersections of translates. The two names on the same system give the required stationary coupling.

**A coupling estimate.** Use natural logarithms and write $H$ for Shannon entropy. For a law $\nu$ on words of length $m$ and a finite probability vector $q$, one can couple $\nu$ to $q^m$ with expected fraction of mismatches at most
$$
\sqrt{D(\nu\Vert q^m)/(2m)},
$$
where $D$ is relative entropy. Indeed, successively maximally couple each next conditional letter given the preceding letters of the first word to $q$, using fresh randomness. The second word is iid. The mismatch probability at each step is the conditional total variation distance, bounded by Pinsker's inequality by the square root of half the conditional relative entropy. Average and use concavity and the chain rule for $D$. We only use $q$ on its positive support.

For a stationary finite process $V$ put $H_m(V)=H(V_1,\ldots,V_m)$ and $h(V)=\lim_m H_m(V)/m$. By the entropy chain rule and convergence of conditional probabilities given increasing finite pasts, $h(V)$ equals the conditional entropy of the next letter given the whole past. If $V_0$ has law $q$, the estimate implies
$$
\bar d(V,\mathrm{iid}(q))\le \sqrt{(H(q)-h(V))/2}. \tag{1}
$$
Indeed the block divergence is $mH(q)-H_m(V)$. Extend each block coupling to full sequences by taking the two conditional extensions independently. Average its translates placing each of the $m$ sites in turn at zero. Any weak subsequential limit is stationary since shifting changes only the two end terms of the average. Such a limit exists by compactness of the finite-alphabet sequence spaces, preserves both marginals and retains the limiting bound on the clopen mismatch event.

**Finite entropy.** First, any name $X$ satisfying the approximation hypothesis is very weak Bernoulli. Couple it stationarily to an iid sequence $U$ of law $q$ per letter so that $Y_i=g(U_{i-r},\ldots,U_{i+r})$ disagrees with $X_i$ with probability below $\eta$. This follows by lifting the approximating coupling over $Y$. Put $V=(X,U)$ and let $A$ be any finite past word $X_{-k+1},\ldots,X_0$. By the chain rule and conditioning on the entire past of $V$,
$$
\begin{aligned}
\mathbb E D(\mathcal L(U_1^m\mid A)\Vert q^m)
 &= I(U_1^m;A)\\
 &\le I(V_1^m;V_{(-\infty,0]})
 = H_m(V)-m h(V)=o(m),
\end{aligned}
$$
where superscripts on words denote the last index and $I$ is mutual information. The bound is uniform in $k$.

For each value of $A$ of positive probability, couple the conditional input word to a fresh word of law $q^m$ by the estimate above. Glue on the conditional $X$ word on the first side and an unconditional copy of the $X$ word on the second side, using the original joint laws with the respective inputs. Averaged over $A$, the expected fraction of mismatches of the two $X$ words is at most
$$
2\eta+2r/m+(2r+1)\sqrt{(H_m(V)-m h(V))/(2m)}.
$$
The first term pays for the two approximations on interior sites, the second discards boundary sites, and each input mismatch affects at most $2r+1$ interior windows. We used concavity again in averaging. First fix the approximation, then let $m$ grow and finally let $\eta$ decrease to zero.

Thus for every $\epsilon>0$, for all sufficiently large $m$ and every $k\ge1$, outside past atoms of total probability below $\epsilon$, the conditional next $m$-word law and the unconditional one admit a coupling with expected mismatch fraction below $\epsilon$ (apply Markov's inequality with mean below $\epsilon^2$). We use the **Ornstein–Weiss very weak Bernoulli theorem** in its finite-generator form. An ergodic automorphism of a standard probability space with a finite generating partition satisfying this past–future coupling condition is Bernoulli.

If $h(S)<\infty$ and $S$ is aperiodic, Krieger's finite generator theorem for ergodic aperiodic automorphisms on standard probability spaces gives a generator with at most $b$ atoms for an integer $b\ge2$ with $\log b>h(S)$. Its name satisfies the condition just proved. Lebesgue spaces here are standard modulo null sets. For the periodic case, the approximation property implies mixing. For any two events use the joint name of their indicators. Its approximating labels at times zero and $j$ are independent for $j>2r$, and replacing both labels changes the joint probability and the product of marginals each by at most $2\eta$. A positive-measure set of points fixed by some $S^d$, $d\ge1$, has full measure by ergodicity. Mixing along multiples of $d$ then makes every event trivial modulo zero, giving the one-symbol shift.

**Infinite entropy.** Compare $S$ with the two-sided shift on iid uniform $[0,1]$ coordinates with completed product measure. Both are ergodic Lebesgue automorphisms with the approximation property and infinite entropy. For the shift, cylinders are independent when their coordinate sets are disjoint, so cylinder approximation gives mixing. Quantizing one coordinate into arbitrarily many equiprobable cells gives infinite entropy. Call either system the receiver and the other the source.

On the receiver, given a finite vector name $P$, we may use any prescribed finite-alphabet iid randomness independent of the entire $P$ process. Here we use the **relative Sinai factor theorem** in the following finite-entropy form. For an ergodic finite-entropy automorphism on a standard probability space with an invariant factor, any finite probability vector of entropy strictly less than the entropy of the automorphism minus that of the factor is realized by a partition whose translates are mutually independent and together generate a process independent of that factor. For a trivial factor this is the ordinary Sinai factor theorem. To apply it for a vector of entropy $a$, choose a finite observable $Z$ on the receiver of entropy rate greater than $h(P)+a$. Use the two-sided joint name system of $(P,Z)$ with its $P$ factor. This is a standard ergodic shift with entropy at least $h(Z)$ and at most $H(P_0,Z_0)$ by the generating coordinate partition and the Kolmogorov–Sinai theorem. Its $P$ factor has entropy $h(P)$ by the same theorem. Pull the iid partition back to the receiver.

We need the following copying step. Suppose $Q$ is a finite vector name on the source and $\pi Q$ is its subvector of old labels, with $\bar d(P,\pi Q)<e$ on the common alphabet. For any $t>0$ we can form a vector name $Q'$ on the receiver with
$$
\bar d(Q',Q)<t,\qquad
\Pr\{\pi Q'_0\ne P_0\}<e+t. \tag{2}
$$
Here the second comparison is on the receiver itself.

Take a stationary coupling witnessing the old error and glue it to the full $Q$ process and an approximation $g(U_{i-r},\ldots,U_{i+r})$ of $Q_i$ with error below $t/3$, where $U$ is iid with letter law $q$. In this joining the projected approximation disagrees with $P_i$ with probability below $e+t/3$.

On the receiver partition the integers stationarily into intervals of length at most $L$ using independent iid cuts of probability $p$ before each site, splitting every interval longer than $L$ into singletons. The probability $\rho$ that a site starts an interval can be made arbitrarily small by taking $p$ small and then $L$ large, since the original interval at zero is almost surely finite. Given the cuts and the whole $P$ name, sample words $U'_B$ independently on these intervals $B$ from the joining's law of $U_B$ given $P_B$. This is a name on the receiver. At each site the independent randomness above need only supply a cut bit and an independent sample for each of the finitely many possible lengths and conditioning words, used at interval starts. Null conditioning words may be assigned arbitrary samples. Conditional on the cuts, each pair $(P_B,U'_B)$ has the prescribed block law. Thus $U'_0$ has law $q$. Set $Q'_i=g(U'_{i-r},\ldots,U'_{i+r})$. The old-label error is at most $e+t/3+2r\rho$ since a window crosses a boundary with probability at most $2r\rho$.

To control the full law, put $d_b=H_b(P)-b h(P)$. For each $\delta>0$ there is a finite $C_\delta$ with $0\le d_b\le \delta b+C_\delta$ for every $b\ge1$. Fix the cuts and let $J$ be the union of the consecutive intervals meeting $[1,N]$. With entropies computed under this conditional law, independence of the cuts from $P$ and the sampling rule give
$$
\begin{aligned}
H(U'_J)
 &= H(P_J)+H(U'_J\mid P_J)-H(P_J\mid U'_J)\\
 &\ge |J|h(P)+\sum_{B\subseteq J}
       \big[H(U'_B\mid P_B)-H(P_B\mid U'_B)\big]\\
 &= |J|H(q)-\sum_{B\subseteq J}d_{|B|}.
\end{aligned}
$$
The sums run over the constituent intervals. The first conditional entropy splits exactly and the subtracted one is bounded above by the sum of its block counterparts. The last equality uses the iid marginal within each block. Discarding the ends of $J$ loses at most $(|J|-N)H(q)$ in entropy. Average over cuts, using that conditioning cannot increase entropy on average, $|J|\le N+2L$ and the expected interval count $1+(N-1)\rho$. Dividing by $N$ and taking the limit gives
$$
H(q)-h(U')\le\delta+C_\delta\rho.
$$
By (1) and a union bound over input windows,
$$
\bar d(Q',Q)\le (2r+1)\sqrt{(\delta+C_\delta\rho)/2}+t/3.
$$
Choose $\delta$ first and then $\rho$ sufficiently small for both bounds in (2). This proves the copying step.

**Passing to an isomorphism.** On each system list a countable family of events generating modulo zero, repeating each infinitely often. Such families exist by Definition 2.3. Start with empty vectors. At stage $j\ge1$ alternate the source, append the indicator of its next listed event to its vector, and apply (2) to this enlarged $Q$ and the receiver's current vector $P$, with $e=2^{1-j}$ and $t=2^{-j}$. Replace the receiver's vector by $Q'$. The old-label hypothesis holds initially and then by the preceding stage. At the end of stage $j$ the vector names are within $2^{-j}$ in $\bar d$, and the probability that any old time-zero label on either side changed at that stage is at most $3\cdot2^{-j}$.

By summability, each coordinate stabilizes almost surely, also at all integer translates. The two limiting arrays have the same law. Indeed, for a fixed finite set of coordinates and times, once the coordinates have been added, the difference of cylinder probabilities at stage $j$ is bounded by the number of times involved times $2^{-j}$, and the probabilities converge by stabilization. On each side every listed event is approximated in measure by its limiting indicators from successive occurrences, with error at most $\sum_{k>j}3\cdot2^{-k}$ for an occurrence at stage $j$. Hence the limiting arrays generate modulo zero, since a subsequence of indicators converging in measure converges almost surely. Pullback from the common array law therefore gives measure-algebra isomorphisms onto both systems, intertwining their actions with the array shift. This proves conjugacy to the iid shift and completes the criterion independently of (i)–(iii).

**(i)** Let $R^n=T$, $n\ge1$, with $R$ measure preserving. Since $R$ commutes with $T$, its inverse is $R^{n-1}T^{-1}$. It is ergodic since every invariant event is $T$-invariant and Bernoulli shifts are mixing by cylinder independence and approximation. The power rule gives $h(R)=h(T)/n$.

Fix a finite observable $f$ and $\epsilon>0$. Under $T$ approximate the vector $(f,f\circ R,\ldots,f\circ R^{n-1})$ with error probability below $\epsilon$ by a function of iid symbols in $[-r,r]$. Thus the $R$-name $X$ admits an approximation in consecutive groups of $n$ letters, group $j$ using inputs $j-r,\ldots,j+r$. The joint law at this stage is stationary under shifts by $n$ letters.

Independently put iid cuts before letters with probability $p\in(0,1)$. Almost surely all resulting intervals are finite. In each interval retain the original iid inputs for groups wholly inside it and supply fresh independent inputs for every other group needed by that interval. Use these inputs for the same group rule and restrict the output to the interval. Conditional on the cuts the output words are independent, because the retained input sets are disjoint and the replacements are private to each interval. At a site with no cut within $D=(r+2)n$ positions the original approximation is unchanged. Thus the error probability at each site is at most $\epsilon+(2D+1)p$.

The approximate word law can depend on the starting residue modulo $n$. Remove this dependence by coupling each such word to a word of the same length with the true stationary $X$ law. Indeed the original grouped approximation on that interval supplies a coupling with error below $\epsilon$ at each site, since the replaced inputs have the original iid law. Sample from its conditional distribution given the approximate word, independently across intervals. Now conditional on the cuts we have independent true words, with total error at most $2\epsilon+(2D+1)p$ per site. The joint construction is invariant under translation by $n$, so averaging its $n$ translates gives a stationary coupling with the same bound and the same independent-word marginal given the cuts.

Replace the letters of intervals longer than $L$ by a fixed label. This costs at most the probability that the origin's interval exceeds $L$, tending to zero. The resulting marginal is a finite sliding-block function of iid data. At each site supply the cut bit and independent sample words of every length $1,\ldots,L$. Within radius $L$ one can detect a short interval containing the site and read the appropriate letter from the sample at its beginning. Taking $\epsilon$ small, then $p$ small, then $L$ large verifies the approximation hypothesis, so $R$ is Bernoulli.

The measure-preserving category in line 56 matters here. If a “root” meant merely a measurable map satisfying the power equation, take a completed fair two-sided shift $(Y,\mathcal B_Y,\mu,S)$ and two copies with the same measurable sets on each, putting all mass on copy zero. This space is Lebesgue modulo zero and $T(y,i)=(Sy,i)$ is Bernoulli by restriction to copy zero. The measurable map interchanging copies by $(y,0)\mapsto(y,1)$ and $(y,1)\mapsto(Sy,0)$ squares to $T$ but does not preserve the measure.

**(ii)** For an invertible Lebesgue factor, lift each finite observable by the factor map. Its name law is unchanged and the cylinder approximation above applies on the Bernoulli extension. Ergodicity descends by pullback, so the criterion applies. The stray symbol on line 64 has no defined role. Reading the conclusion as “is a Bernoulli automorphism” gives the following failure for general factors.

**Source defect.** The literal statement that every factor is a Bernoulli automorphism fails for Definition 2.6 without an invertibility qualification. Using completed product measures, projection from the fair two-sided binary shift to coordinates $0,1,\ldots$ is a factor map onto the one-sided shift. It preserves the product law and intertwines the shifts. The latter shift is not invertible modulo zero. The event that the initial symbol is zero is independent of the entire inverse-image sigma-algebra, yet has probability $1/2$. It cannot belong to that algebra modulo zero. Thus it cannot be a Bernoulli automorphism as defined in 4.12.

**(iii)** The bounds $\ell$ and $n$ in the two displays disagree. For a finite list whose full join is the whole algebra modulo zero, the last factor already gives a conjugacy. For the inverse limit specified in words, take the join over the whole increasing sequence. Assume first that $T$ is an automorphism on a Lebesgue space. The §2.3 factors identify their measure algebras with the $\mathcal F_j$ modulo zero. For an invariant event $E$, the conditional expectation $\mathbb E[1_E\mid\mathcal F_j]$ is invariant since $T^{-1}\mathcal F_j=\mathcal F_j$ modulo zero. It therefore equals the constant $m(E)$ by factor ergodicity. These expectations converge in $L^1$ to the indicator by martingale convergence, proving ergodicity. Likewise approximate any finite observable by choosing the label with largest conditional probability given $\mathcal F_j$, breaking ties in label order. The conditional probabilities converge almost surely to the cell indicators, so the error tends to zero. Its entire name is coupled stationarily to the original name with that same single-site error. On the Bernoulli factor approximate this new observable by an iid window as above. The two errors add by the triangle inequality for $\bar d$ (join the couplings conditionally independently over the common name). Thus the criterion gives the conclusion without an entropy bound.

If §2.3 is used with a merely measure-preserving $T$ on a Lebesgue space, the hypotheses still force **invertibility modulo zero**. Indeed, pullback $T^{-1}$ acts onto each factor algebra modulo zero because the associated factor is an automorphism. Its range on the full measure algebra is a $\sigma$-algebra containing all the factor algebras, hence is the whole algebra. Theorem 2.7 gives invertibility modulo zero. Passing to an invertible representative preserves the factor actions on measure algebras, so the preceding proof gives Bernoulli conjugacy.

Pointwise bijectivity as in Definition 1.1(c) cannot be deduced this way. Adjoin to a completed fair two-sided shift $(Y,S)$ a disjoint countable null set $\mathbb N_0$ with all subsets measurable. Let $T$ act as $S$ on $Y$ and as $k\mapsto\lfloor k/2\rfloor$ on the null set. This is measure preserving on a Lebesgue space but is not injective. Let $\pi$ fix $Y$ and send all the added points to the all-zero fixed point. Then $\pi T=S\pi$, and $T$ maps each fibre onto the next. Thus the constant sequence $\mathcal F_j=\pi^{-1}\mathcal B_Y$ satisfies $T\mathcal F_j=\mathcal F_j$ even for direct images, has full join modulo zero, and has the Bernoulli quotient $S$ at every stage. This distinguishes the literal pointwise conclusion from the inverse-limit assertion for automorphisms.

The ambient Lebesgue hypothesis matters if one extends the factor construction beyond §2.3. Take a completed fair two-sided shift $Y$ and duplicate every point, giving $X=Y\times\{0,1\}$ only the sets pulled back from $Y$, with their original probabilities. Shift the first coordinate and preserve the second. The partition into pairs realizes the Bernoulli quotient and its saturated algebra is the whole algebra, so a constant sequence suffices under that extension. Yet no conull set separates the two copies by measurable sets, whereas a Lebesgue space has a conull set separated by measurable sets by Definition 2.3. Thus even full measure-algebra conjugacy alone cannot supply the space requirement of Definition 4.12.

If strict inclusions are desired in either example for (iii), use for $Y$ the completed product of countably many independent fair two-sided shifts, with the simultaneous shift. Compose the quotient to $Y$ at stage $j$ with projection onto its first $j$ shifts. These Bernoulli factors increase strictly by independence and generate modulo zero by the product construction. The maps still take each fibre onto the next, and the same obstructions remain.
