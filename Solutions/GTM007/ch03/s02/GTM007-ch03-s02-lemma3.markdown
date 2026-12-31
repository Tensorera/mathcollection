# Lemma 3 (``Dirichlet theorem'').

**Status:** Solved

[Chapter III, §2.2, reader check following Lemma 3](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch03-s02-ss02-existence-of-rational-numbers-with-given-hilbert-symbols.tex#L45-L47)

The requested check concerns the logical independence of the proof in Chapter VI from Chapters III–V. Trace the argument backwards from the [corollary to Theorem 2](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s04-ss01-density.tex#L17-L23). Write $h=\phi(m)$ and $G=(\mathbf Z/m\mathbf Z)^\times$. For $a$ prime to $m$, [Lemma 9](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s04-ss03-proof-of-theorem-2.tex) uses [finite character orthogonality](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s01-ss02-orthogonality-relations.tex) to obtain, for real $s>1$,

```math
\sum_{p\equiv a\pmod m}p^{-s}=\frac1h\sum_{\chi\in\widehat G}\chi(a)^{-1}\sum_{p\nmid m}\chi(p)p^{-s}.
```

The orthogonality identity follows from [finite abelian duality](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s01-ss01-duality.tex). For a nonidentity element, multiplying the character sum by a character nontrivial there preserves the sum and forces it to vanish. At the identity the sum is $h$.

[Lemmas 7 and 8](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s04-ss02-lemmas.tex) use the logarithms of the Euler products. Terms involving prime powers of exponent at least two are uniformly bounded as $s$ decreases to $1$, since their absolute sum is at most $\sum_{n\ge2}1/(n(n-1))$. The principal character contributes $\log(1/(s-1))+O(1)$ by the [simple pole of zeta](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s03-ss02-the-zeta-function.tex). The other logarithms stay bounded by [Theorem 1](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s04-density-and-dirichlet-theorem.tex), whose nonvanishing argument is the key dependency to check.

Indeed, [the nonprincipal series](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s03-ss03-the-l-functions.tex) are holomorphic for $\Re s>0$ by periodicity, zero period sums and [Abel summation](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s02-ss04-ordinary-dirichlet-series.tex). A zero at $1$ would cancel the principal factor's only pole there and make the product over all characters holomorphic throughout that half-plane. By [Lemma 6 and Proposition 13](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s03-ss04-product-of-the-l-functions-relative-to-the-same-integer-m.tex), its local factor at $p\nmid m$ is $(1-p^{-fs})^{-h/f}$, where $f$ is the order of $p$ in $G$. This uses only restriction of characters to a cyclic subgroup and character extension. Its expansion has nonnegative coefficients and includes $p^{-hs}$ with coefficient at least one because $f\mid h$. Thus the product series dominates $\sum_{(n,m)=1}n^{-hs}$ coefficientwise. At $s=1/h$ the latter diverges, already on $n=1+km$. This contradicts [Proposition 7 on nonnegative Dirichlet series](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s02-ss03-dirichlet-series-with-positive-coefficients.tex), which gives convergence throughout the positive half-plane under the proposed continuation.

Consequently the prime sum in the displayed identity grows like $h^{-1}\log(1/(s-1))$. A finite set of primes would give a bounded sum. This also covers $m=1$, when only the principal character occurs. The [quadratic character example in Proposition 5](../../../../ConvertedLatex%28EN%29/GTM007/chapters/ch06-s02-examples.tex#L29) refers to Chapter IV, but no step above needs that example. The proof uses finite group theory, elementary arithmetic and complex analysis independently of Chapters III–V.
