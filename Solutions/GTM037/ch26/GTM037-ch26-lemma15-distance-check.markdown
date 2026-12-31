# Lemma 26.15 — Exact ordinal distances

**Label:** “$v_{0} - v_{1} = m$”

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L307)

**Status:** Solved

The finite-distance definition in the source is off by one. Distance zero means $v_0=v_1$. For $m>0$ require $v_1<v_0$ and exactly $m-1$ points strictly between them. The half-open interval then has exactly $m$ points. For $m,n>0$, require positive divisibility of the distance by $\omega^m$ and exactly $n-1$ internal points whose distances from $v_1$ are positive multiples of $\omega^m$. If the distance is $\omega^m q$, these internal points correspond precisely to $0<j<q$, so the count forces $q=n$.

For a sum of consecutive Cantor normal form terms, existentially quantify the intermediate endpoints and require each successive distance to equal its prescribed summand. Associativity gives the required total. Conversely the partial sums added to the starting point give the witnesses. Include the exponent-zero summand using the corrected finite formula. Thus every distance below $\omega^\omega$ is definable.
