# 5.1.1. Examples. (II). Endomorphisms of the quasicyclic group

**Label:** 5.1.1. Examples. (II). Endomorphisms of the quasicyclic group

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss01-definitions.tex#L112)

**Status:** Solved

Put $P=\mathbf C_{p^\infty}$ and choose the compatible generators $\varepsilon_n$ of order $p^n$ from line 104. Every endomorphism $f$ maps $\varepsilon_n$ to a $p^n$th root, hence to $\varepsilon_n^{k_n}$ for a unique residue $k_n$ modulo $p^n$. Applying $f$ to $\varepsilon_{n+1}^p=\varepsilon_n$ gives $k_{n+1}\equiv k_n\pmod{p^n}$.

Compatible sequences are closed under coordinatewise addition, negation and multiplication because reduction is a ring homomorphism. The constant zero and one sequences supply the identities, and all ring laws hold coordinatewise. For the endomorphism ring, addition is pointwise multiplication of values in the multiplicatively written abelian group $P$. It adds exponents, while composition multiplies exponents. Thus $f\mapsto(k_n)$ is a ring homomorphism.

Conversely, given a compatible sequence, define $xf=x^{k_n}$ whenever $x\in\mathbf C_{p^n}$. Passage to any larger index leaves this value unchanged by compatibility. Any two elements lie in a common finite cyclic subgroup, where the rule is a homomorphism. This constructs the inverse map. Since the union of these subgroups is $P$, the correspondence is injective as well as onto, proving the ring isomorphism in (8). Passing to units gives its automorphism-group assertion.
