# II§14 Lemma 14.6, full invariance verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s14-equational-logic-and-fully-invariant-congruences.tex#L116-L128)

**Label:** II§14 Lemma 14.6, full invariance verification

**Status:** Solved

Let $\alpha$ be an endomorphism of $\mathbf T(X)$ and suppose $K\models p\approx q$. For any $\mathbf A\in K$ and valuation $v:X\to A$, let $\widehat v:\mathbf T(X)\to\mathbf A$ be evaluation. The composite $\widehat v\circ\alpha$ is the evaluation determined by $x\mapsto\widehat v(\alpha x)$, since it is a homomorphism agreeing with that assignment on the generators. Therefore

```math
\widehat v(\alpha p)=(\widehat v\circ\alpha)(p)
=(\widehat v\circ\alpha)(q)=\widehat v(\alpha q).
```

Thus $K\models\alpha p\approx\alpha q$. This is invariance of the term-pair congruence under every endomorphism, as required.
