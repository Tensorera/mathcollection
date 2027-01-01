# Remarks after Corollary 4.18.1 (2) — two-sided symbolic coding

**Label:** Remarks after Corollary 4.18.1 (2) — two-sided symbolic coding

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L138-L155)

Let $Y=\{1,\ldots,k\}^{\mathbb Z}$ with its product topology. The finite alphabet is compact discrete, so the countable product is compact metrizable, for example by a summable weighted sum of coordinate disagreement indicators. The left and right shifts have continuous coordinate projections and are inverse homeomorphisms.

For an invertible $T$ and finite partition $\xi=\{A_i\}$ define $\phi(x)_n=i$ exactly when $T^nx\in A_i$. Then $\phi(Tx)_n=\phi(x)_{n+1}$, proving $\phi T=S\phi$. For the cylinder specifying $i_j$ at $s\le j\le r$, its preimage is $\bigcap_{j=s}^rT^{-j}A_{i_j}$. These cylinders generate the Borel sigma-algebra, so $\phi$ is measurable. Define $\mu=\phi_*m$. Then $\mu(S^{-1}B)=m(T^{-1}\phi^{-1}B)=\mu(B)$ and $\phi$ preserves measure by definition.

The image of the pullback homomorphism is exactly the measure algebra represented by $\bigvee_{n\in\mathbb Z}T^{-n}\mathcal A(\xi)$, because individual coordinate cylinders give its generators, and inverse images commute with the sigma-algebra operations. This pullback is injective by preservation of measure and intertwines the transformations. It is onto exactly when $\xi$ generates modulo zero. Thus a generator gives a conjugacy. If $T$ is ergodic, the preimage of any shift-invariant event is invariant modulo zero, proving ergodicity of $\mu$.

For $T=I$, the names are constant sequences and the image algebra consists of all unions of partition cells modulo zero. It fails to be onto whenever the partition algebra is proper modulo zero. It can be onto if the partition already generates the whole measure algebra. The resulting law need not be a product law, as a nontrivial random constant sequence shows. A stationary random phase on the periodic binary word $0011$ gives a law that is not first-order Markov: given a current zero, the next symbol can be either value, whereas the preceding symbol distinguishes the two cases.

**Source defects.** Line 155 describes only individual $A_i$ in the image for the identity and asserts nonsurjectivity without the proper-algebra qualification. It also applies Krieger's theorem to every ergodic invertible transformation without retaining the finite-entropy and Lebesgue-space assumptions. A finite-alphabet shift has entropy at most $\log k$ by its coordinate generator, so it cannot represent an infinite-entropy system. Under the applicable hypotheses Krieger's theorem and the construction above give the claimed symbolic realization. Distinct Bernoulli probability vectors already supply many ergodic invariant measures on a fixed alphabet of size at least two.
