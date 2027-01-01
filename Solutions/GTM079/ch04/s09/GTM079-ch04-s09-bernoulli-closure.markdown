# Theorem 4.29 (i)–(iii)

**Label:** Theorem 4.29 (i)–(iii)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L56-L68) · [General factor definition](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L56-L68)

**(i)** If $R^n=T$ with $T$ a Bernoulli automorphism, $R$ is invertible modulo zero, with inverse $R^{n-1}T^{-1}$ since $R$ commutes with its power. Ornstein's Bernoulli root theorem for automorphisms of standard probability spaces says that an automorphism whose positive power is Bernoulli is Bernoulli. Applying it gives the first assertion. The entropy is necessarily $h(T)/n$ by the power rule, including infinite entropy.

**(ii)** The Bernoulli factor theorem of Ornstein applies to invertible factors, equivalently to factors represented by a sigma-algebra invariant in both time directions in the automorphism setting. It gives the Bernoulli property of every such factor.

**(iii)** For an increasing sequence $\mathcal F_n$ invariant under $T$ in both directions, the factor maps between successive levels are compatible because the pullback algebras are nested. If their join is $\mathcal B$ modulo zero, the system is their measure-theoretic inverse limit. Ornstein's inverse-limit theorem for Bernoulli automorphisms on standard probability spaces gives the Bernoulli property when every one of these factors is Bernoulli. The proof of this deep input is referred out by the source. The varying upper bounds on line 66 are understood as an infinite sequence and its full join.

**Source defect.** The literal statement that every factor is a Bernoulli automorphism fails for Definition 2.6 without an invertibility qualification. Projection from the fair two-sided binary shift to coordinates $0,1,\ldots$ is a factor map onto the one-sided shift. It preserves the product law and intertwines the shifts. The latter shift is not invertible modulo zero: the event that the initial symbol is zero is independent of the entire inverse-image sigma-algebra, yet has probability $1/2$. It cannot belong to that algebra modulo zero. Thus it cannot be a Bernoulli automorphism as defined in 4.12. The unrestricted assertion in (ii) cannot be established.
