# Definition 8.4

**Label:** Definition 8.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s05-the-distribution-of-periodic-points.tex#L18-L26)

For $0<N_n(T)<\infty$ the probability intended by the corrupted display is $\nu_n=N_n(T)^{-1}\sum_{x\in F_n(T)}\delta_x$. On $F_n(T)$ the restriction of $T$ has inverse $T^{n-1}$, so it permutes this finite set. Consequently $T_*\nu_n=\nu_n$. Every weak limit is invariant, since integration against $g\circ T$ and $g$ gives equal values for every continuous $g$.

Finiteness alone does not make the definition meaningful at indices with $N_n(T)=0$. For the transposition of two points this happens at all odd indices. The displayed convergence requires eventually nonempty fixed-point sets or an explicit restriction to indices where the probabilities exist. The source does not specify this qualification.

The normalization is forced by total mass one and confirmed by the proof of Theorem 8.17. Explicitly, for every $g\in C(X)$ one requires
$$
\lim_{n\to\infty}\frac{1}{N_n(T)}\sum_{x\in F_n(T)}g(x)=\int g\,d\mu.
$$
This determines at most one law. With the full limit convention finitely many missing initial terms do not matter. A limit along nonempty indices is a different convention and requires those indices to be unbounded (an irrational circle rotation has none). Thus the display is malformed and the hypotheses insufficient to define probabilities for every $n$. The definition by itself asserts no existence of a limit.
