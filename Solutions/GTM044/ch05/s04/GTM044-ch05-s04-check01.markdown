# Chapter V, Lemma 4.6 — Choosing the next hypersurface

**Label:** Lemma 4.6

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s04-a-ring-theoretic-characterization-of-nonsingularity.tex#L61)

**Status:** Solved

At an intermediate stage with component primes $\mathfrak p_i$ and common target ideal $\mathfrak q=I(W)$, each component has dimension greater than $\dim W$, so $\mathfrak q\not\subseteq\mathfrak p_i$. Choose $a_i\in\mathfrak q\setminus\mathfrak p_i$ and, for $j\ne i$, choose $b_{ij}\in\mathfrak p_j\setminus\mathfrak p_i$ using incomparability. Put $h_i=a_i\prod_{j\ne i}b_{ij}$. Primality gives $h_i\notin\mathfrak p_i$, and $h_i$ belongs to every other component prime and to $\mathfrak q$.

Thus $h=\sum_i h_i$ belongs to $\mathfrak q$ and reduces to the nonzero class of $h_i$ modulo each $\mathfrak p_i$. This construction also handles a single component, for which the empty product in the text alone would give $1$. Intersecting with $V(h)$ drops the dimension of every surviving component by one and retains $W$. Iteration gives the required $r-s$ equations.
