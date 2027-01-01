# Chapter 15 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L121-L141)

**Status:** Solved

(i) The common kernel of the $f_i$ and all scalar multiples of its vectors lie in the left side of (9). Thus $g$ vanishes on that kernel, and J gives $g=\sum_i a_if_i$. Conversely choose $\delta=\varepsilon/(1+\sum_i|a_i|)$. The triangle inequality proves (9).

(ii) For each $g\in\mathcal L$ the neighborhood $U(g;1)$ contains a base member, so (i) puts $g$ in the span of that member's finite defining family. Thus the union of all defining families generates $\mathcal L$. An arbitrary local base may be replaced by a basic neighborhood inside each member without increasing cardinality. For infinite base cardinality $\kappa$ the union of the finite families has cardinality at most $\kappa$, proving the dimension bound. A finite local base has a smallest neighborhood after intersection. Every vector in it belongs to all zero-neighborhoods and thus to the common kernel of $\mathcal L$. This kernel can be a neighborhood only if it is the whole space, by absorption. Hence in this case $\mathcal L=0$, which also satisfies the bound. Translation preserves local weight.

(iii) The dual of an infinite-dimensional normed space is infinite dimensional, since its separating functionals could otherwise embed the space into a finite-dimensional coordinate space. It is Banach and cannot have countable Hamel dimension by Baire's theorem applied to the increasing finite-dimensional spans of a proposed basis. Part (ii) rules out a countable weak local base and hence metrizability. If $E$ is itself Banach and infinite dimensional the same argument makes $j(E)$ uncountably dimensional. This family induces the weak-star topology on $E^*$, which therefore also fails first countability.

For the nested-base observation suppose $\mathcal V$ is such a base. Choose $V_1\in\mathcal V$ and a basic $U_1\subset V_1$. If $F_n$ is the span of the defining functionals of $U_n$, choose $g\in E^*\setminus F_n$ and take $V_{n+1}\in\mathcal V$ inside $U_n\cap U(g;1)$, then a basic $U_{n+1}\subset V_{n+1}$. By (i), $F_{n+1}$ contains $F_n$ and $g$, so these finite-dimensional spans strictly increase. No basic neighborhood can lie inside every $V_n$, because its finite defining span would contain all $F_n$ by (i). Thus for each $V\in\mathcal V$ some $V_n$ fails to contain $V$. Nestedness forces $V_n\subset V$. The resulting countable base contradicts (iii).
