# Theorem 6.5

**Label:** Theorem 6.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L138-L152)

Choose a countable uniformly dense family $(f_j)$ in $C(X)$. Given a sequence of probabilities, successively extract subsequences on which the integrals of $f_1,f_2,\ldots$ converge. This is possible because the integrals of $f_j$ lie in the compact complex disc of radius $\|f_j\|_\infty$. The diagonal subsequence $(\nu_n)$ has convergence for each fixed $f_j$.

For any $f\in C(X)$ and any $j$,

$|\nu_n(f)-\nu_m(f)|\le2\|f-f_j\|_\infty+|\nu_n(f_j)-\nu_m(f_j)|$.

First approximate $f$ and then let $m,n$ grow. Thus the integrals form a Cauchy sequence for every $f$. Define $J(f)=\lim_n\nu_n(f)$. Passing to limits shows that $J$ is linear, positive, normalized and bounded by $\|f\|_\infty$. Theorem 6.3 represents $J$ by a probability $\nu$, and the defining limits give $\nu_n\to\nu$ weak*. This is sequential compactness, equivalent to compactness by Theorem 6.4.

Alternatively the normalized positive functionals form a weak* closed subset of the dual unit ball, since the normalization and each positivity inequality are weak* closed conditions. Banach–Alaoglu gives the same conclusion. Together with convexity and metrizability this proves the final observation.
