# GTM064 · Chapter 3 · 3.1.1. Some Problems (a)–(g)

- **Label:** 3.1.1. Some Problems (a)–(g)
- **Statement:** [§3.1.1, line 82](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch03-s01-definition-and-first-properties-of-convolution.tex#L82)
- **Status:** Partial

Write $A=L^1(T)$, with normalized measure $\mu$, and $e_n(x)=e^{inx}$. We use $\|\widehat f\|_\infty\le\|f\|_1$ (2.3.2), $\|f*g\|_1\le\|f\|_1\|g\|_1$ (3.1.2), and $\widehat{f*g}=\widehat f\widehat g$ (3.1.5).

**(a)** The Fourier transformation is an injective algebra homomorphism into $c_0(\mathbb Z)$ by 2.3.8 and 2.4.1. This is an algebraic isomorphism onto its image. An inverse bounded for the supremum norm would contradict $\|D_N\|_1\to\infty$ by (5.1.10) and $\|\widehat D_N\|_\infty=1$ for $D_N=\sum_{|n|\le N}e_n$.

**(b)** A continuous nonzero complex algebra homomorphism $\gamma:A\to\mathbb C$ must have $\gamma(e_n)\ne0$ for some $n$, by polynomial density (2.4.4). Idempotence implies $\gamma(e_n)=1$. Since $f*e_n=\widehat f(n)e_n$, applying $\gamma$ gives $\gamma(f)=\widehat f(n)$. Each such evaluation is onto by scalar multiples of $e_n$.

**(c)** An identity would have every Fourier coefficient one, contradicting 2.3.8. Nevertheless the Cohen–Hewitt factorization theorem applies. In its Banach algebra form, a Banach algebra with bounded left approximate identity satisfies $A=A*A$. Here the normalized indicators of arcs shrinking to zero have norm one and converge under convolution to the identity on every $L^1$ element by translation continuity. Hence every element factors. This also follows directly from 7.5.1 with $E=L^p(T)$ and $p=1$.

**(d)** An idempotent has $\widehat e(n)^2=\widehat e(n)$ for each $n$. The coefficients belong to $\{0,1\}$ and tend to zero, so only finitely many equal one. Uniqueness gives precisely the sums $\sum_{n\in F}e_n$ for finite sets $F$, including the empty set. The converse follows by multiplying coefficients.

**(e)** An exact Fourier-support criterion for a subalgebra $B$ to have no zero divisors is that the supports of the transforms of any two nonzero members intersect. Indeed disjoint supports are equivalent to zero product by uniqueness. There are nontrivial examples. Take $f=\sum_{j\ge1}2^{-j}e_j$ and the algebra of convolution polynomials in $f$ with zero constant term. The transform of such a polynomial $P$ is $P(2^{-j})$ at positive indices and zero elsewhere. A nonzero polynomial has only finitely many roots, so any two nonzero members have intersecting supports.

We first prove a fact useful also in (f). For any closed subalgebra $B$, any $f\in B$, and any nonzero value $\lambda$ of $\widehat f$, the polynomial $u_E=\sum_{n\in E}e_n$ for $E=\{n:\widehat f(n)=\lambda\}$ belongs to $B$. Indeed, only finitely many indices have $|\widehat f(n)|\ge |\lambda|$. By interpolation choose a polynomial $P$ equal to one at $\lambda$ and zero at zero and at every other coefficient value of modulus at least $|\lambda|$. Write $P_*(f)$ for evaluation using convolution powers. We claim
$$
P_*(f)*(f/\lambda)^{*k}\longrightarrow u_E\quad\text{in }L^1.
$$

Let $p$ be a trigonometric polynomial with $\|f-p\|_1<|\lambda|/2$, let $F$ be the finite union of its frequencies and the indices with $|\widehat f(n)|\ge |\lambda|$, and put $q=f-p$. Outside $F$, the transforms of $f$ and $q$ agree. The operator $R_Fh=h-\sum_{n\in F}\widehat h(n)e_n$ is bounded on $L^1$. Consequently $R_F(f^{*k})=R_F(q^{*k})$ by uniqueness and $\|R_F(f^{*k})\|_1\le(1+|F|)\|q\|_1^k$. After division by $|\lambda|^k$ this tends to zero. Multiplication by $P_*(f)$ is bounded, and on $F$ the convergence follows termwise. Closedness gives $u_E\in B$.

Now suppose the closed subalgebra $B$ has no zero divisors and is nonzero. By uniqueness some member has a nonzero coefficient, so the preceding argument gives a nonzero idempotent $e=u_E\in B$. For every $g$ in $B$, $e*(g-e*g)=0$, so absence of zero divisors implies $g=e*g$. This embeds the algebra into a finite coordinate algebra. A finite-dimensional complex algebra with identity $e$ and no zero divisors is one-dimensional, since multiplication by any $g$ has an eigenvalue $c$ and $(g-ce)*v=0$ for a nonzero eigenvector $v$. Conversely every line spanned by a nonzero idempotent has no zero divisors, as does the zero algebra vacuously. This is the closed case of (e) stated in [Volume II, 11.3.9](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L226).

**(f)** For the proposed disjoint finite blocks the equalities $\widehat f(j)=\widehat f(k)$ within a block and $\widehat f(j)=0$ off their union are kernels of continuous linear functionals. Their intersection is closed and is preserved by coordinatewise multiplication of transforms. Thus these examples are closed subalgebras. Denote this algebra by $M$ and the closed linear span of the block sums $u_{S_k}$ by $m$. Discard empty blocks and allow finite or empty families.

Every closed subalgebra $B$ determines a unique such family up to ordering for which
$$
m\subseteq B\subseteq M.
$$
Indeed, on the set $S$ of indices where some member of $B$ has nonzero coefficient, identify $j,k$ when $\widehat f(j)=\widehat f(k)$ for every $f\in B$. Each class $C$ containing $j$ lies in a finite nonzero level set $E$ of a member with nonzero coefficient at $j$, by 2.3.8. Thus the classes are finite and give $B\subseteq M$. By (e), $u_E\in B$. For each $k\in E\setminus C$ take $g_k\in B$ separating $j$ and $k$. Starting with $u_E$, convolve successively with
$$
\frac{u_E*g_k-\widehat g_k(k)u_E}{\widehat g_k(j)-\widehat g_k(k)}.
$$
Each factor has coefficient one throughout $C$ and zero at its designated $k$. The result is $u_C$, also when no factors are needed. This proves $m\subseteq B$. Conversely the block sums distinguish different blocks and detect their union, proving uniqueness. In particular $m$ is exactly the closure of the trigonometric polynomials in $B$, since each such polynomial is a finite linear combination of block sums.

**Why the proposed description fails.** The blocks are the Rudin classes of $B$ on $S$ in [Volume II, 11.3.1–11.3.3](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L12). We record the common zero set $\mathbb Z\setminus S$ separately, since even for a finite common zero set, constancy there alone would allow a nonzero value. By (d), every idempotent of $B$ is a sum of finitely many whole block sums. Conversely each $u_C$ is idempotent, and $u_C*u_{C'}=0$ for distinct blocks. Hence $m$ is exactly the closed subalgebra generated by the idempotents of $B$.

Kahane's theorem as stated in [Volume II, 11.3.4(a),(c)](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L132) gives a closed convolution subalgebra $B$ of $L^1(T)$ which is not generated as a closed algebra by its idempotents, even with uniformly bounded cardinalities of its finite Rudin classes. Take such a $B$. Then
$$
m\subsetneq B\subseteq M.
$$
The closed subalgebra **$m$ itself** is a counterexample. Its block sums detect every index in $S$ and separate every two distinct blocks, while $m\subseteq M$ forces the same zeros and within-block equalities. Thus any description of $m$ by the proposed rule would use exactly these blocks and would give $m=M$, a contradiction. The strict inclusion supplied by the theorem is $m\subsetneq B$ and does not require $B\ne M$.

For fixed blocks, $m$ is an ideal of $M$ since convolution with any member of $M$ scales each block sum. Hence the intermediate closed subalgebras correspond by image and inverse image to closed subalgebras of $M/m$ (closedness follows from the quotient topology).

Every element of this quotient has spectral radius zero. Indeed, given $f\in M$ and $\varepsilon>0$, choose a trigonometric polynomial $p$ within $\varepsilon$ of $f$ in $L^1$. Let $F$ be the union of all blocks meeting the frequencies of $p$, together with those frequencies themselves. This is finite, and $f^{*k}-R_F(f^{*k})$ is a finite combination of block sums. Thus by the estimate in (e),
$$
\|(f+m)^k\|_{M/m}\le (1+|F|)\varepsilon^k.
$$
Taking $k$th roots gives $\lim_{k\to\infty}\|(f+m)^k\|^{1/k}=0$ by arbitrariness of $\varepsilon$. This is the spectral radius by the spectral radius formula applied in the unitization of the complex Banach algebra $M/m$.

**When the approximation works.** For $f\in M$, write $a_C$ for the value of $\widehat f$ on $C$. If $f\in L^2(T)$, Parseval gives
$$
\left\|f-\sum_{C\in H}a_Cu_C\right\|_2^2
=\sum_{C\notin H}|C|\,|a_C|^2\longrightarrow 0
$$
as the finite families $H$ exhaust the blocks. Hence $f\in m$ since $\|\cdot\|_1\le\|\cdot\|_2$ on this probability space (11.3.7).

For all of $M$, a sufficient condition is a uniform bound $D$ on the **diameters** $\max C-\min C$ (compare 11.3.4(b)). This includes the case of only finitely many nonsingleton blocks. Indeed, let $f\in M$ and choose $r_C\in C$ for each block. Replace the Fejér weight $w_N(n)=\max(1-|n|/(N+1),0)$ throughout $C$ by $w_N(r_C)$. This gives the finite sum
$$
p_N=\sum_C w_N(r_C)a_Cu_C\in m,
$$
since only representatives in $[-N,N]$ contribute. The coefficients of $p_N-\sigma_N f$, where $\sigma_N f$ is the Fejér mean, vanish outside $[-N-D,N+D]$. On $C$ their moduli are at most $D\|f\|_1/(N+1)$ by the Lipschitz bound for $w_N$. Thus by orthogonality
$$
\|p_N-\sigma_N f\|_1\le\|p_N-\sigma_N f\|_2
\le \sqrt{2(N+D)+1}\,\frac{D\|f\|_1}{N+1}\longrightarrow 0.
$$
By (g), $\sigma_N f\to f$ in $L^1$, so $m=B=M$. The uniform bound on cardinalities in Kahane's counterexample gives no such control of diameters.

**Maximal proper closed subalgebras.** These are precisely
$$
\{f\in A:\widehat f(j)=0\},\qquad
\{f\in A:\widehat f(j)=\widehat f(k)\}\quad(j\ne k)
$$
as in [Volume II, 11.3.11](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L236). Each is a closed subalgebra of codimension one (test the defining functional on $e_j$), hence maximal. Every proper closed $B$ lies in one of these. Otherwise $S=\mathbb Z$ and every block is a singleton, so $B$ contains every $e_n$ and equals $A$ by density.

The proposed block description therefore fails in general, even though it covers all maximal proper closed subalgebras. The author explicitly leaves the general classification in (f) unresolved [at the end of 3.1.1](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch03-s01-definition-and-first-properties-of-convolution.tex#L120).

**(g)** For a closed ideal $J$ let $S=\{n:\widehat f(n)\ne0\text{ for some }f\in J\}$. For $n\in S$ choose such an $f$. The identity $f*e_n=\widehat f(n)e_n$ gives $e_n\in J$. Conversely, if $\widehat h$ vanishes off $S$, every Fejér mean $\sigma_N h=\sum_{|n|\le N}w_N(n)\widehat h(n)e_n$ belongs to $J$.

For any $h\in A$, we have $\sigma_N h=F_N*h$ since expanding the square gives
$$
F_N(x)=\frac{1}{N+1}\left|\sum_{j=0}^N e^{ijx}\right|^2
=\sum_{|n|\le N}w_N(n)e_n(x).
$$
Thus $F_N\ge0$ and $\int F_N\,d\mu=1$. For $0<\delta\le|x|\le\pi$ the geometric sum gives $F_N(x)\le 1/((N+1)\sin^2(\delta/2))$. Splitting the convolution integral at $\delta$ yields
$$
\|\sigma_N h-h\|_1\le
\sup_{|y|<\delta}\|h(\cdot-y)-h\|_1+
\frac{2\|h\|_1}{(N+1)\sin^2(\delta/2)}.
$$
First choose $\delta$ small by $L^1$ translation continuity (2.2.4), then take $N$ large. Hence $\sigma_N h\to h$ in $L^1$. Closedness now gives $J=\{h\in A:\widehat h=0\text{ off }S\}$. For every $S\subseteq\mathbb Z$ this space is closed by continuity of the coefficients and is an ideal by the convolution theorem.
