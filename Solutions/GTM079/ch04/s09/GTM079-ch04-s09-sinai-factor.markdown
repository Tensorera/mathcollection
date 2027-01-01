# Remarks after Theorem 4.32 (3)

**Label:** Remarks after Theorem 4.32 (3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-remarks.tex#L8) · [Factor monotonicity](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-entropy-of-a-measure-preserving-transformation.tex#L132)

Necessity of the entropy bound follows from factor monotonicity. If $\phi T=S\phi$ and $\phi$ preserves measure, every finite observation block of $S$ pulls back to a block of $T$ of exactly the same distribution. Taking entropy rates and then suprema gives $h(S)\le h(T)$.

For sufficiency use Sinai's Bernoulli factor theorem in the form for ergodic invertible transformations of Lebesgue probability spaces: for a prescribed Bernoulli probability law of entropy at most that of the system there is an independent identically distributed factor process with that law. The positive-entropy, ergodicity, invertibility and standard-space hypotheses in the remark are exactly those needed for this application. The zero-entropy Bernoulli target, if included, is the trivial factor.

For the process supplied by the theorem let $Y$ be its state observation and set $\psi(x)_j=Y(T^jx)$ for $j\in\mathbb Z$. The preimage of a cylinder is the intersection of the prescribed observation events, so independence gives the Bernoulli cylinder probabilities. Thus $\psi$ pushes the measure forward to the desired product law, and $\psi T=\sigma\psi$ follows coordinatewise. Composing with the Bernoulli model isomorphism for $S$ gives the factor map on conull domains. This argument invokes the deep factor-existence theorem cited in the remark.
