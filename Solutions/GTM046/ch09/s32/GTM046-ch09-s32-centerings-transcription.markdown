# 32.1. Centerings.

**Label:** 32.1. Centerings.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch09-s32-centerings-martingales-and-a-s-convergence.tex#L4-L107)

**Status:** Solved

Let $S_0=0$, $S_n=\sum_{i=1}^n X_i$, $\mathcal F_0$ trivial, $\mathcal F_n=\sigma(X_1,\ldots,X_n)$ and let $E_{n-1}$ denote conditional expectation given the preceding field. For square-integrable terms put $D_n=X_n-E_{n-1}X_n$. Then $E_{n-1}D_n=0$ and $E(D_jD_k)=0$ for $j<k$ by conditioning, and $ED_n^2\le\operatorname{Var}X_n$ by orthogonal projection. If $M_k=\sum_{j\le k}D_j$, stopping at the first crossing of $|M_k|\ge a$ by time $N$ gives $a^2P(\max_{k\le N}|M_k|\ge a)\le EM_N^2$ by conditional Jensen on each first-hit event. More generally for $p\ge1$ and differences in $L^p$, the same argument gives $a^pP(C)\le E(1_C|M_N|^p)$ for that crossing event $C$, since $E_k M_N=M_k$. Applied to tails with $p=2$ this proves almost sure convergence whenever $\sum ED_n^2<\infty$, since the probability of a tail oscillation exceeding $2a$ then tends to zero for every rational $a>0$.

In particular $S_n=M_n+\sum_{j\le n}E_{j-1}X_j$ converges a.s. when the variance series is finite and the predictable sum converges a.s. Also $\sigma(S_1,\ldots,S_n)=\mathcal F_n$ by differencing, so conditionally centered integrable terms give $E_{n-1}S_n=S_{n-1}$ in the sums' own filtration.

For truncations $Y_n=X_n1_{|X_n|<c}$ the three sufficient series are $\sum P(|X_n|\ge c)<\infty$, $\sum E(Y_n-E_{n-1}Y_n)^2<\infty$, and almost sure convergence of $\sum E_{n-1}Y_n$. The first Borel–Cantelli lemma removes the truncations and the preceding argument treats the centered series. Applying the same argument to $D_n/b_n$ for positive $b_n\uparrow\infty$ and using Kronecker's lemma proves stability when $\sum\operatorname{Var}(X_n)/b_n^2<\infty$.

A conditional median $m_n$ can be chosen as the lower conditional half-quantile by taking an infimum over rational thresholds. The two conditional half-mass inequalities imply $|m_n-a|^p\le2E_{n-1}|X_n-a|^p$ for predictable $a$ and $p>0$, by using the half-line beyond the median on the side away from $a$. Thus the centering bounds transfer with fixed constants, although median residuals need not have zero conditional mean.

**Median maximal inequality and convergence (§32.1 A–B).** Put $S_0=0$, $\mathcal F_0$ trivial and $m_{k,N}=\mu(S_k-S_N\mid\mathcal F_k)$. The centered quantity is $S_k-m_{k,N}$. For any $\mathcal F_l$-measurable $Z$, split the first crossing of $|S_k-m_{k,N}-Z|\ge a$, $l\le k\le N$, by time and sign. On a positive crossing the conditional chance that $S_k-S_N\le m_{k,N}$ is at least half, forcing $S_N-Z\ge a$ on that intersection. Reverse both inequalities for negative crossings. Summing disjoint contributions bounds the crossing probability by $2P(|S_N-Z|\ge a)$.

If $S_n\to S$ in probability choose strictly increasing $n_j$ with $P(|S_{n_j}-S|\ge2^{-j})\le2^{-j}$. Apply the bound with $l=n_j,N=n_{j+1},Z=S_l,a=2^{1-j}$. The probabilities are summable, so Borel–Cantelli and $S_{n_j}\to S$ almost surely give $S_k-m_{k,n_{j+1}}\to S$ almost surely on the successive blocks $n_j\le k<n_{j+1}$. The corrections thus tend to zero in probability. With zero conditional medians of the remainders no corrections are needed. In general indicators of rare events (take independent Bernoulli variables of probabilities $1/n$ as $S_n$, with $X_n=S_n-S_{n-1}$) show why convergence in probability alone fails by Borel–Cantelli.

**Dominated stability (end of §32.1).** Write $U=|X|$, $b_n=n^{1/r}$ and $Y_n=X_n1_{\{|X_n|<b_n\}}$. Here $0<r<2$. Either domination implies marginal domination by taking expectations. For $x>0$, counting positive integers at most $(U/x)^r$ gives
\[
 x^r\sum_{n\ge1}P(U\ge n^{1/r}x)\le EU^r\le x^r\left(1+\sum_{n\ge1}P(U\ge n^{1/r}x)\right).
\]
Thus $\sum P(X_n\ne Y_n)\le EU^r$. For $p>r$, integrating the marginal tails against the increasing function $u\mapsto\min(1,(u/b_n)^p)$ gives
\[
\sum_n E|Y_n/b_n|^p\le E\sum_n\min(1,U^pn^{-p/r})\le C_{p,r}EU^r
\]
by splitting at $U^r$ and bounding the remaining power tail by integration (for $U<1$ use $U^p\le U^r$). For $r<1$ take $p=1$ and use absolute convergence and Kronecker. Otherwise take $p=2$ and apply the centered argument above. Finitely many actual changes disappear after normalization. For $1<r<2$ the predictable tail corrections are absolutely summable after division termwise by $b_n$, since their expected absolute sum is bounded by $E[U\sum_{n\le U^r}n^{-1/r}]\le C_r EU^r$. Apply Kronecker again. For $r=1$ conditional domination bounds $|E_{n-1}(X_n-Y_n)|$ for $n\ge K$ by $E_{n-1}(U1_{\{U\ge K\}})$ by tail integration. For every integer $K$ the latter converges almost surely to the expectation conditional on $\bigvee_n\mathcal F_n$ by upward martingale convergence. These limits decrease to zero almost surely, so the corrections tend to zero and so do their Cesàro means.

Necessity of the three series fails even for convergent sums. Take $X_{2j-1}=Z_j/\sqrt j$, $X_{2j}=-X_{2j-1}$ for independent fair signs $Z_j$. The odd centered variances have divergent sum for every fixed truncation level.

**Scope and concordance.** The transcription concerns the chapter's convergence and stability arguments. Independence itself is not a centering condition. Below are the extensions and the limits of the transfers, including the normed sums. In the supplied Volume I the references in §32.1 to 16.3–4 and 17.1C–17.2 match [§17.3–4](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch05-s18-borel-strong-law-of-large-numbers-in-the-bernoulli-case.tex#L187) and [§18.1C–18.2](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch05-s19-18-convergence-and-stability-of-sums-centering-at-medians-and-symmetrization.tex#L209) by content. Throughout, $S_n=\sum_{i\le n}X_i$, $E_j=E(\cdot\mid\mathcal F_j)$, and $P_j$ denotes the corresponding conditional probability. Predictable means measurable at the preceding time. The conditional arguments work with any increasing filtration to which the variables are adapted. When specializing to independent summands we use the natural filtration. Bounds on increments used in exponential estimates are deterministic almost sure bounds.

**[§16](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch05-s16-concept-of-independence.tex#L185).** For real sequences the product-law construction becomes successive integration against the conditional laws given the previous coordinates. These kernels exist by regular conditional distribution on standard Borel spaces (finite real histories and real values). Iterating the tower property proves the formula for bounded Borel functions of each finite history, hence determines the path law by the cylinder uniqueness theorem. In particular
$E(Hg(X_n))=E(H E_{n-1}g(X_n))$
for bounded past $H$ and bounded Borel $g$. The conditional factor is constant for every such $g$ exactly when $X_n$ is independent of its past, by taking indicators. Centering imposes only a first-moment identity. Even for conditionally centered terms, $X_n=B Z_n$ with independent fair signs and an independent fair zero-one $B$ has a nontrivial tail event $\{|X_n|=1\text{ i.o.}\}$, also the divergence event of its series. The marginal probabilities sum to infinity.

The useful replacement for the zero-one criterion is
\[
 \{A_n\text{ i.o.}\}=\{Q_\infty=\infty\}\quad\text{a.s.},\qquad
 Q_n=\sum_{i\le n}p_i,\quad p_i=P_{i-1}(A_i),\quad A_i\in\mathcal F_i.
\]
Indeed the differences $(1_{A_i}-p_i)/(1+Q_i)$ have total expected square at most $E\sum p_i/(1+Q_i)^2\le\int_0^\infty(1+x)^{-2}dx$. Apply the first paragraph and pathwise Kronecker on divergence. On bounded $Q$ the unweighted centered series converges by summation by parts since $1+Q_i$ has finite variation there. Thus occurrences are finite there. In particular for adapted terms tending to zero the conditional tail series converges at every fixed positive threshold. The same test handles eventual equality of two adapted sequences. Finitely many changes preserve convergence of series and limits after division of sums by $b_n$.

**§§17.1–3, variance and truncation.** Write $v_i=E_{i-1}D_i^2$, $V_n=\sum_{i\le n}v_i$. For integrable differences the extended identity $EM_n^2=EV_n$ follows by conditioning the square on $\{|M_{i-1}|\le L\}$ and then increasing $L$ to infinity at each step. Unrestricted cross products need not be integrable (take $D_1=H,D_2=HZ$ with centered integrable $H$ of infinite second moment and independent fair sign $Z$). In particular the variance bound above gives $L^2$ convergence by completeness if $EV_\infty<\infty$, and $M_n/b_n\to0$ in $L^2$ if $EV_n=o(b_n^2)$. For indicators the conditional variances are at most $1/4$, so both the weak and strong laws hold after subtracting the successive conditional probabilities, by §32.1 E with $b_n=n$. A limiting average of these probabilities gives the corresponding limit for the frequencies.

On $\{V_\infty<\infty\}$ there is a.s. convergence of $M$ even without finite $EV_\infty$. Apply the first paragraph to $D_i1_{V_i\le L}$ for each integer $L$, since their total expected square is at most $L$. Conversely, if $|D_i|\le d$ and $\tau$ is the first crossing of $|M_i|\ge a$, the stopped differences $1_{\tau\ge i}D_i$ give
\[
 E V_{n\wedge\tau}=E M_{n\wedge\tau}^2\le(a+d)^2,\qquad
 P(\tau>n,V_n\ge u)\le(a+d)^2/u\quad(u>0).
\]
This recovers the lower Kolmogorov bound for deterministic $V_n>0$ with $d=2c$ when $|X_i|\le c$. Letting $n\to\infty$, then $u\to\infty$, and taking integer $a$, bounded paths have finite bracket $V_\infty$ a.s. Thus for bounded differences convergence is equivalent a.s. to finite conditional variance sum. Unconditional variance divergence alone does not suffice, as the example with $B$ shows (even a.s. convergence is possible by taking $X_n=1_{N\ge n}Z_n$ for independent finite $N$ with $P(N\ge n)=1/n$).

Consequently in the three-series implication above one may replace the first two sums by a.s. finite sums of conditional probabilities and conditional variances. On their common finiteness event convergence is equivalent to convergence of the predictable truncated means. The paired signs example shows why one cannot infer both hypotheses from convergence. Identical marginal laws alone also give no moment converse to stability. For $0<r<1$ take all $X_n=H$ with $H$ finite and $E|H|^r=\infty$. For $1<r<2$ use the same example with $H$ integrable of infinite $r$th moment and subtract the conditional means. For $r=1$ even the uncentered averages of $H,-H,H,-H,\ldots$ tend to zero for nonintegrable finite $H$.

**§17.4.** Let $W_i=X_i/b_i$ (also allow $b_i\equiv1$ for series alone), $c_i>0$, and $g_i$ continuous nondecreasing from zero with $g_i(x)\ge A x^2$ below $c_i$ and $g_i(x)\ge B$ at and above it, for uniform $A,B>0$. Put $R_i=W_i1_{|W_i|<c_i}$. It suffices that
\[
 \sum_i\left[P_{i-1}(|W_i|\ge c_i)+E_{i-1}g_i(|R_i|)\right]<\infty\quad\text{a.s.}
\]
Indeed the second term controls $A$ times the conditional variance of $R_i$. Either summability of $E_{i-1}g_i(|W_i|)$ or of
\[
 \int_0^{c_i}P_{i-1}(|W_i|\ge x)\,dg_i(x)
 =E_{i-1}g_i(|R_i|)+g_i(c_i)P_{i-1}(|W_i|\ge c_i)
\]
suffices by conditional integration, as do the unconditional versions by Tonelli. Hence $\sum (X_i-h_i)/b_i$ converges a.s. for $h_i=E_{i-1}(X_i^{b_i c_i})$, and $\sum_{i\le n}(X_i-h_i)/b_n\to0$ a.s. for $b_n\uparrow\infty$. Under the full moment test a uniform lower bound $g_i(x)\ge Cx$, $C>0$, below or above the cutoff allows $h_i=0$ or $h_i=E_{i-1}X_i$, respectively, whenever the latter means exist. The absolute normalized change is bounded by $C^{-1}E_{i-1}g_i(|W_i|)$. This works index by index, giving the powers $x^{r_i}$, $0<r_i\le2$, cutoff one, with zero below exponent one and conditional means otherwise. The quadratic integral gives exactly the tail integral test with weight $2x$ on $[0,1]$. The dominated case proved above uses $0<r<2$ and $n^{1/r}$ as in §32.1. For the endpoint $r=1$ the conditional tail comparisons can be taken simultaneously by taking rational thresholds increasing to each positive threshold and using continuity of probability on decreasing events.

The common cutoff $b_n c_n$ inside the second sum printed in §17.4 A does not follow from Kronecker. For $b_i=i$, take deterministic $X_i=1$ at odd indices and zero otherwise, $c_i=1$ at odd indices and $i^{-2}$ otherwise, $g_i(x)=\min((x/c_i)^2,1)$. The full moment sum is finite but at even $n$ the common cutoff excludes all ones and the normalized residual is $1/2$.

**§18.1, copies and medians.** For a conditional law $K$ of a real variable given $\mathcal G$, take $m=\inf\{q\in\mathbb Q:K(({-}\infty,q])\ge1/2\}$. This is measurable and finite a.s. by the limits of the distribution function. Right continuity gives the lower half-line inequality and the left limit gives the other one. Translation by a known quantity and scaling by a known real preserve the median property with the corresponding transformation (negative scaling interchanges sides). For a martingale the bound above gives
$|m_{k,N}|^2\le2E_k(V_N-V_k)$
when $S=M$ is square integrable. Thus if these future conditional variances are bounded by a constant $v$, the positive-crossing proof gives
$P(\max_{k\le N}M_k\ge a)\le2P(M_N\ge a-\sqrt{2v})$.
In general the same first-hit argument works whenever success has conditional probability at least $\alpha$ on each disjoint hit event, giving at least $\alpha$ times their total probability.

Given one common field $\mathcal G$, draw a copy $Y'$ of a real sequence $Y$ independently given $\mathcal G$ from its conditional path law (a standard Borel space), on an extension. Write $Y^s=Y-Y'$, $m_j=\mu(Y_j\mid\mathcal G)$ and take $\mathcal G$-measurable $a_j$. Each difference is conditionally symmetric with conditional characteristic function $|E(e^{itY_j}\mid\mathcal G)|^2$. For a finite interval $I$, writing $E_G=E(\cdot\mid\mathcal G)$ and $P_G=P(\cdot\mid\mathcal G)$,
\[
 \tfrac12 P_G(\max_I|Y_j-m_j|\ge x)
 \le P_G(\max_I|Y_j^s|\ge x)
 \le 2P_G(\max_I|Y_j-a_j|\ge x/2),\qquad x>0.
\]
Condition on the whole original path and $\mathcal G$ at the first crossing. The copy lies on the opposite weak side of the median with probability at least half. This proves the lower bound, also one-sided. The triangle inequality gives the upper bound. For one coordinate, integration of the lower bound and the power triangle inequality give
$\tfrac12 E_G|Y_j-m_j|^p\le E_G|Y_j^s|^p\le2\max(1,2^{p-1})E_G|Y_j-a_j|^p$.
Thus $Y_j-a_j\to0$ in probability or a.s. iff both $Y_j^s\to0$ and $m_j-a_j\to0$ in that mode. Use singletons for probability and increasing finite intervals exhausting each tail for a.s. convergence, then subtract. In particular this treats deterministic centerings of $S_n/b_n$ with trivial $\mathcal G$.

For successive conditioning one can instead draw $X'_i$ from the past kernel using fresh independent uniforms independent of the entire original sequence (inverse distribution functions). Given the enlarged past the pair is conditionally iid. The single-coordinate bounds apply, and the first-hit lower bound still holds by conditioning on the original path. The two paths need not have the same joint law. For convergence to zero of the coordinates the same equivalence with predictable $a_i$ and successive medians follows by applying the conditional occurrence criterion to the singleton inequalities for each rational threshold (ordinary integration suffices in probability). One must not assume that sums of these differences have symmetric future remainders.

**§18.2 I, series.** For numerical centerings, essential convergence is still equivalent to a.s. convergence of the series of differences with an independent *whole-path* copy. Subtract two converging centered series in one direction. In the other, Fubini fixes a single copy path whose terms serve as the constants. For predictable centerings put $U_i=X_i-\mu(X_i\mid\mathcal F_{i-1})$, $R_i=U_i^c$. The two-series sufficient test is
\[
 \sum P_{i-1}(|U_i|\ge c)<\infty,\qquad
 \sum E_{i-1}(R_i-E_{i-1}R_i)^2<\infty\quad\text{a.s.}
\]
It gives convergence of $\sum(U_i-E_{i-1}R_i)$ directly by §17 above, also if both sums have finite expectations. A sufficient copy test is summability of $E_{i-1}\min(|X_i-X'_i|^2,c^2)$ by integrating the singleton lower bound up to $c$. The paired signs violate the variance test for any chosen odd medians eventually, yet their original series converges. Conversely $X_i=B$ for all $i$ satisfies both tests but no numerical centering can give convergence on both values of $B$. Even zero conditional medians of individual terms alone do not center their sums, as iid Bernoulli terms of parameter $1/4$ show by the strong law.

In fact, allowing arbitrary predictable subtractions gives a different exact answer to the existence question. They can make the series converge a.s. iff $U_i\to0$ a.s. Necessity follows because the centered terms must tend to zero, so the successive-median comparison just proved applies. For sufficiency take $U_0=0$ and subtract $\mu(X_i\mid\mathcal F_{i-1})+U_{i-1}$, making the sums telescope to $U_n$.

The convergence-in-probability implication with remainder corrections is precisely B proved above. For independent terms those medians can be chosen deterministic and hence tend to zero numerically. For dependent terms convergence of laws need not imply convergence in probability (take $S_n$ independent fair signs). Products of marginal characteristic functions no longer test convergence. Paired signs divided by $\sqrt j$ as above have the same marginals as fully independent signs with those scales, whose series diverges a.s. by the bounded-difference variance test. The paired series converges but its marginal product tends to zero for every $t\ne0$, since $\prod_{j\le m}\cos^2(t/\sqrt j)\to0$ by the quadratic expansion. Conversely $X_i=B/i$ has divergent sums on $B=1$ and marginal product of moduli positive near zero by $\sum i^{-2}<\infty$ and $|Ee^{itB/i}|=|\cos(t/(2i))|$, yet no numerical centering works on both paths. Even the unmodified product criterion with continuity at zero fails as a sufficient test if $B$ here is replaced by a fair sign, by uniform convergence of the cosine product on compact intervals.

A characteristic-function version that does survive uses the joint law. Put $L_{mn}(t)=E_m e^{it(S_n-S_m)}$. Convergence in probability to some finite variable is equivalent to
\[
 \int_{-1}^1 E(1-\Re L_{mn}(t))\,dt\longrightarrow0\qquad(n\ge m\to\infty).
\]
Indeed this integral is the expectation of $2(1-\sin y/y)$ at $y=S_n-S_m$, with value zero at zero. This bounded continuous function is bounded away from zero off each neighborhood of zero. Thus the test is exactly the Cauchy criterion in probability, which suffices by completeness for convergence in probability of finite real random variables. Part B then applies. In the independent case $L_{mn}$ is the product over the intervening indices. If the laws of $S_n$ converge weakly, the characteristic functions converge pointwise to a function continuous and equal to one at zero, hence nonzero near zero. Taking ratios there and integrating on this smaller symmetric interval gives the test by dominated convergence (rescale $y$). This explains the step lost under dependence.

Even for bounded martingale differences, a.s. convergence need not give mean-square convergence (the random $N$ example). Nor does convergence in probability force a.s. convergence. In successive independent blocks $k\ge2$, with probability $1/k$ start a simple symmetric walk at zero and run to its first positive-time return to zero or a deterministic time $L_k$, whichever comes first, padding the block with zeros. Otherwise use only zeros. These are bounded martingale differences by independence of the next sign. Choose $L_k$ so the conditional failure to return given activation is at most $2^{-k}$, possible by recurrence of the one-dimensional simple symmetric walk. Only finitely many blocks end nonzero a.s., so endpoints converge a.s. to a finite variable. Throughout block $k$ the chance of differing from the preceding endpoint is at most $1/k$, proving convergence in probability to that variable. Infinitely many independent activations give unit jumps a.s.

**§18.2 II, stability.** Let $n_0=0$, $B_k=b_{n_k}$ with $1<q\le B_k/B_{k-1}\le Q<\infty$ eventually, and $l=n_{k-1},N=n_k$. For any adapted sums $H$ starting at zero set
\[
 T_k=(H_N-H_l)/B_k,\qquad
 W_k=\max_{l<j\le N}|H_j-H_l|/B_k.
\]
Then $H_n/b_n\to0$ a.s. iff $W_k\to0$ a.s. iff for each rational $x>0$, $\sum_k P_l(W_k\ge x)<\infty$ a.s. Indeed necessity uses monotonicity of $b$, and sufficiency follows since $H_N/B_k=\sum_{i\le k}(B_i/B_k)T_i\to0$ by the geometric bound on the row sums and vanishing fixed coefficients (split off a finite initial segment). Within a block use $B_k/b_j\le Q$. The last equivalence uses the occurrence criterion in the endpoint filtration.

For $H=S$ put $d_k=\mu(T_k\mid\mathcal F_l)$. Suppose $T_k-d_k\to0$ a.s., equivalently the corresponding conditional tail sums are finite. Then
\[
 \frac{S_j-C_j}{b_j}\to0\quad\text{a.s.},\qquad
 C_j=\sum_{i\le k}B_i d_i+\mu(S_j-S_N\mid\mathcal F_j),\quad l<j\le N.
\]
Indeed the centered endpoints tend to zero after normalization by the geometric argument. The proof of A conditional on $\mathcal F_l$, with $Z=S_l+B_k d_k$, bounds the conditional probability of a corrected block oscillation above $xB_k$ by $2P_l(|T_k-d_k|\ge x)$. Apply the occurrence criterion and the ratio bound. For independent increments the corrections can all be numerical, so the median comparison transfers this to centering at $\mu(S_j/b_j)$ after normalization. Conversely numerical stability gives numerical block stability by endpoint subtraction and hence median block stability. For general dependence an endpoint test without corrections fails even for $|X_j|<b_j$ and conditional mean centering. In block $k$ run a symmetric walk with step $B_k/(2Q)$ until return as above, now always activating, taking $b_j=B_k=2^k$ throughout each block and $Q=2$. Endpoint tails are summable but every first step has fixed positive normalized magnitude. With zero conditional remainder medians the endpoint test for $H$ itself does work by A with $Z=H_l$. For martingale differences another sufficient test is summability of $E_l T_k^2$ a.s. by conditional Kolmogorov. This includes $\sum ED_j^2/b_j^2<\infty$ by summing expectations.

**[§19.1, exponential estimates](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch05-s20-19-exponential-bounds-and-normed-sums.tex#L8).** Use martingale differences on a finite block, condition throughout on its initial field, and denote the block sum by $H$, its partial sums by $H_j$, and its total conditional variance by $V=\sum v_i$ over the block. Suppose $|D_i|\le d$ and $V\le s^2$ a.s., $s>0$, and write $c=d/s$. For $x>0$,
\[
 P_l(\max H_j\ge sx)\le
 \begin{cases}
 \exp[-x^2(1-xc/2)/2],&xc\le1,\\
 \exp[-x/(4c)],&xc\ge1 .
 \end{cases}
\]
Indeed for $t>0$, $tc\le1$, the log conditional moment generating function $K_i(t)=\log E_{i-1}e^{tD_i/s}$ satisfies
\[
 K_i(t)\le (t^2v_i/2s^2)(1+tc/2).
\]
Expand the exponential using $E_{i-1}|D_i|^m\le d^{m-2}v_i$ for $m\ge2$ and $\sum_{m\ge3}1/m!=e-5/2<1/4$. The exponential of $tH_j/s-\sum_{i\le j}K_i(t)$ within the block is a positive mean-one martingale by conditioning. Stop at the first crossing or the block end and take $t=x$ or $1/c$, respectively. The same estimates apply to the negative side. A zero size or variance bound makes the block identically zero and its positive-threshold tail bound zero.

For the lower estimate assume **$V=s^2$ a.s.** For each $\gamma>0$ there are $\delta>0,x_0<\infty$ such that for $x\ge x_0$, $xc\le\delta$,
\[
 P_l(H>sx)\ge e^{-(1+\gamma)x^2/2}.
\]
The joint smallness restriction matters, since a fixed finite sum is bounded. To prove it, set $Y=H/s$. For $|t|c\le1/2$, the expansion just used gives
$K_i(t)=t^2v_i(1+O(|t|c))/(2s^2)$
with absolute uniform error constants, since $t^2v_i/s^2\le t^2c^2$ and $\log(1+z)=z+O(z^2)$ near zero. Summing and using the mean-one martingale gives
$\log E_l e^{tY}=t^2(1+O(|t|c))/2$.
Choose small $h>0$, $t=(1+h)x$. Under conditional weighting by $e^{tY}/E_l e^{tY}$ the probability outside $(x,(1+2h)x)$ is at most
$2\exp[-h^2x^2/2+O_h(x^3c)]$
by exponential Markov at $\pm hx$, using the expansion at $t,t\pm hx$. Take $\delta$ small enough that this is at most $2e^{-h^2x^2/4}$ and then $x_0$ large so it is at most half. Removing the weight gives at least
\[
 \tfrac12\exp\{-[ (1+h)(1+2h)-(1+h)^2/2+O_h(\delta)]x^2\}.
\]
Choose $h$ first so the constant without error is strictly below $(1+\gamma)/2$, then shrink $\delta$ and enlarge $x_0$ as needed. All estimates are uniform in the initial history.

A useful consequence when $V=s^2$ is $E_l H^4\le C(s^4+d^4)$ by integrating the two tails (bound their sum by $2e^{-x^2/4}+2e^{-x/(4c)}$). Since $E_lH^2=s^2$, Cauchy–Schwarz gives $P_l(|H|>s/2)\ge(3s^2/4)^2/E_lH^4$. Thus if block increments after normalization are uniformly bounded and the normalized total conditional variances are deterministic, endpoint convergence to zero in probability forces those variances to vanish. Then the future conditional variance at every point is bounded by the same vanishing total. The median shift estimate in §18.1 and conditional A therefore give $P_l(W_k\ge x)\le2P_l(|T_k|\ge x/2)$ eventually for each $x>0$. This recovers the expectation-centered block corollary with conditional tail sums, including the independent case. Likewise for a single sequence of bounded differences with deterministic $V_n$, if $V_n\to\infty$ the fourth-moment argument rules out tightness, hence weak convergence to a probability law. Otherwise there is $L^2$ and a.s. convergence. This gives all four modes of the improved convergence lemma under that variance hypothesis.

**§19.2.** Keep the geometric blocks of §18.2 and take $H=M$ there. Suppose $|D_n|\le d_n$ with $d_n/b_n=o(1/\log\log b_n)$, and the block sum of $v_i/B_k^2$ is bounded a.s. by deterministic $t_k^2$. If for every $a>0$
\[
 \sum_k\exp(-a^2/t_k^2)<\infty
\]
(zero terms for zero variance), then $M_n/b_n\to0$ a.s. Indeed $e_k=\max_{l<i\le N}d_i/B_k=o(1/\log k)$ since $\log B_k$ is of order $k$. The two upper estimates bound $P_l(W_k\ge a)$ by $2e^{-a^2/(4t_k^2)}+2e^{-a/(4e_k)}$, summable. A merely positive lower ratio as printed in §19.2 allows singleton blocks with $b_n=\sqrt n$ and independent fair signs. Then $t_n^2=1/n$ passes the test but the normalized sums tend in law to a standard normal by the iid central limit theorem (mean zero, variance one).

If the variance bound is equality a.s., stability also implies the test. Then $T_k\to0$ a.s., $t_k\to0$ by the fourth-moment observation, and the conditional endpoint tails are summable. Fix $a>0$. Where $a e_k/t_k^2\le\delta$ use the lower estimate with $x=a/t_k$ and $\gamma=1$ to dominate the series term by $P_l(T_k>a)$ eventually. Else the term is at most $e^{-a\delta/e_k}$, summable. This proves the converse in this case.

Brunk's sufficient condition needs no deterministic variance assumption. If $r\ge1$ and $\sum E|D_i|^{2r}/i^{r+1}<\infty$, then $M_n/n\to0$ a.s. Indeed the discrete Burkholder–Davis–Gundy upper inequality for a finite real martingale starting at zero with differences in $L^p$, $p=2r\ge2$, bounds the expected $p$th power of the block maximum of absolute partial sums by
$C_p E(\sum D_i^2)^r\le C_p m^{r-1}\sum E|D_i|^{2r}$
on a block of length $m$. These moments exist by hypothesis. On $(m,2m]$, $m=2^k$, divide by $(2m)^{2r}$ and sum. The result is finite by the given series, so the normalized maxima tend to zero a.s. and §18.2 applies. For originally uncentered terms the moment hypothesis on $X_i$ suffices by conditional Jensen and the power triangle inequality.

**§19.3.** Suppose $V_n=s_n^2$ is deterministic, $s_n\to\infty$, and $|D_n|\le d_n=o(s_n/u_n)$ where $u_n=\sqrt{2\log\log s_n^2}$ for large $n$. Then
\[
 \limsup M_n/(s_nu_n)=1,\qquad \liminf M_n/(s_nu_n)=-1\quad\text{a.s.}
\]
Indeed $s_n^2-s_{n-1}^2\le d_n^2$ implies $s_n/s_{n-1}\to1$. For $R>1$ choose $n_k$ first reaching $s_n\ge R^k$, so $s_{n_k}\sim R^k$, $u_{n_k}^2=2\log k+O(1)$ and $\max_{i\le n_k}d_i=o(s_{n_k}/u_{n_k})$ by eventual monotonicity of $s/\sqrt{2\log\log s^2}$ and splitting off a finite prefix. For $\eta>0$ take $1<R<1+\eta$. The upper estimates through $n_k$ with threshold $(1+\eta)s_{n_{k-1}}u_{n_{k-1}}$ bound the absolute crossing probability by
$2k^{-((1+\eta)/R)^2+o(1)}$.
Summability and monotonicity give the upper bound $1+\eta$ for the absolute normalized sums eventually.

Now take $R$ large. The block standard deviation $w_k=(s_{n_k}^2-s_{n_{k-1}}^2)^{1/2}\sim s_{n_k}\sqrt{1-R^{-2}}$. For $0<\eta<1$, the lower estimate at $x=(1-\eta)u_{n_k}$ applies since $x\max_{i\le n_k}d_i/w_k\to0$. Choose $\gamma$ so $(1+\gamma)(1-\eta)^2<1$. The conditional probabilities of block increases above $xw_k$ have divergent sum by comparison with $k^{-(1+\gamma)(1-\eta)^2}$. Thus these occur infinitely often. Subtracting the preceding endpoint bound $2s_{n_{k-1}}u_{n_{k-1}}$ gives limsup at least $(1-\eta)\sqrt{1-R^{-2}}-2/R$. Take countable limits $R\to\infty$, $\eta\downarrow0$, and repeat for $-M$.

**Why marginal variances cannot simply be retained in §19.** For stability take independent blocks of $k^4$ steps with $b_n=2^k$ in block $k$. With independent probability $1/k$ activate the entire block, using independent fair signs times $2^k/k^2$, otherwise zeros. These are martingale differences, the size bound holds, and the marginal normalized block variance $1/k$ passes every exponential series test. But conditional on activation the normalized endpoint increment has variance one and fourth moment at most three (expand the fourth power), so exceeds $1/2$ in absolute value with probability at least $3/16$ by Cauchy–Schwarz. Independent blocks violate endpoint stability a.s. This also contradicts a marginal-variance exponential upper bound at that threshold. For the iterated-logarithm law take $D_n=B Z_n$ as in §16. The marginal $s_n^2=n/2$ and the size bound qualify, yet the limsup is zero on $B=0$ and $\sqrt2$ on $B=1$ by the law just proved for fair signs. Even the upper/lower class dichotomy can fail, for instance at boundary zero in this example. Thus the conditional hypotheses in these extensions are substantive. The invitation to investigate more general dependence models in the remark of §32.1 is separate from the transcription.
