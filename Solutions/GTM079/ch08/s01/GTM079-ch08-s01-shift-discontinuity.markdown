# §8.1 — Discontinuity of the entropy map for the two-sided shift

**Label:** §8.1 — Discontinuity of the entropy map for the two-sided shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L69-L71)

The word counts and probabilities in line 71 specify the bilateral binary shift $X=\{0,1\}^{\mathbb Z}$ despite the malformed product notation. Its $T^p$-fixed points are precisely the repetitions of binary words of length $p$, so there are $2^p$ such points, including those of smaller least period. The shift permutes them. Their uniform probability $\mu_p$ is consequently invariant. Every finite partition join on this support has at most $2^p$ positive atoms, so its entropy is at most $p\log2$ independently of the join length. Thus $h_{\mu_p}(T)=0$.

Let $\mu$ be the fair independent product law. If $f$ depends only on coordinates in a finite set $J$, choose $p>\max J-\min J$ for nonempty $J$. These coordinates have pairwise distinct residues modulo $p$, so their joint law under a uniformly sampled period-$p$ word is exactly the fair product law. Hence $\int f\,d\mu_p=\int f\,d\mu$ for all sufficiently large $p$. Continuous finite-coordinate functions form a uniformly dense algebra by Stone–Weierstrass. Uniform approximation therefore gives $\mu_p\to\mu$ weak*. The independent coordinate generator gives $h_\mu(T)=\log2$. The zero-entropy approximants prove discontinuity at $\mu$.
