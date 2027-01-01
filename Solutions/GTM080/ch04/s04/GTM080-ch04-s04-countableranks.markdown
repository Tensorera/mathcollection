# Indecomposable Torsion-Free Abelian Groups

**Label:** Indecomposable Torsion-Free Abelian Groups — countable ranks

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s07-indecomposable-torsion-free-abelian-groups.tex#L6-L36)

Let $I$ be a nonempty finite or countably infinite index set, choose $0\in I$ as a distinguished index, and take a rational vector space with basis $e_i$ for $i\in I$. Choose pairwise distinct primes $p_i$ for $i\in I$ and $q_i$ for $i\ne0$. Let $G$ be generated additively by $p_i^{-m}e_i$ and $q_i^{-m}(e_0+e_i)$ for all applicable indices and $m\ge0$. It is torsion-free and has rank $|I|$ because it contains the basis and lies in its rational span.

For any fixed $i$, the coordinates other than $i$ of every generator have denominators prime to $p_i$. The same holds for every member of $G$. An element divisible in $G$ by every power of $p_i$ must therefore have all these other coordinates zero, since a nonzero rational number with denominator prime to $p_i$ has finite $p_i$-adic valuation. Hence the elements of infinite $p_i$-height lie on $\mathbb Qe_i$.

For $i\ne0$, all coordinates outside $0,i$ and the difference of coordinates $0$ and $i$ have denominators prime to $q_i$ on every generator. Infinite $q_i$-height therefore forces membership in $\mathbb Q(e_0+e_i)$. Endomorphisms preserve infinite heights at each prime. Since $e_i$ has infinite $p_i$-height, any endomorphism sends it to $c_i e_i$ for some rational $c_i$. Applying the same argument to $e_0+e_i$ gives $c_0=c_i$. Thus every endomorphism is scalar on the basis and on all of $G$ by clearing denominators. A scalar idempotent is zero or one. A nontrivial direct decomposition would give a different idempotent projection, proving indecomposability.
