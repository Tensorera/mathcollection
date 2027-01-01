# Proposition 2.7

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s03-unique-factorization-domains.tex#L64)

**Label:** Proposition 2.7

**Status:** Solved

(i) Factor the numerator of each nonzero fraction in the UFD $A$. A prime element $p$ becomes a unit if $(p)$ meets $S$. Otherwise $(S^{-1}A)/(p)\cong S^{-1}(A/(p))$ is a nonzero domain, so $p$ remains prime. Discarding the unit factors gives a factorization into primes, which is unique up to order and associates by primality.

(ii) Put $K=\operatorname{Frac}A$. Separate each nonzero polynomial into its content and a primitive part. The product of primitive polynomials is primitive, since reduction modulo any prime of $A$ gives a product of nonzero polynomials over a domain. Every polynomial in $K[X]$ can be rescaled to a primitive polynomial in $A[X]$ by clearing denominators and removing content. Two primitive polynomials proportional over $K$ differ by a unit of $A$, as follows by comparing contents after clearing the scalar denominator. Factor the primitive part over the Euclidean domain $K[X]$ and rescale each factor to be primitive. The product agrees with the original primitive part up to a unit. These primitive irreducibles remain irreducible in $A[X]$, and uniqueness follows from that over $K[X]$ together with uniqueness of content factorization in $A$. Thus $A[X]$ is a UFD. Induct on the number of variables.
