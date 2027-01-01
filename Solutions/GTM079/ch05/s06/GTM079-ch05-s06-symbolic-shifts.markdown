# §5.6 Examples (3) — The two-sided shift

**Label:** §5.6 Examples (3) — The two-sided shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L206-L228)

First proof. The sets $A_i=\{x:x_0=i\}$ form a finite clopen cover. For any sequence of selected symbols $i_n$, the intersection $\bigcap_{n\in\mathbb Z}T^{-n}\overline{A_{i_n}}$ prescribes all coordinates by $x_n=i_n$. It is a singleton. Thus this cover is a generator, and Theorem 5.22 proves expansiveness.

Second proof. If $x\ne y$, choose $n_0$ with $x_{n_0}\ne y_{n_0}$. In the weighted metric of §5.1 the zero-coordinate term after shifting by $n_0$ gives $d(T^{n_0}x,T^{n_0}y)\ge|x_{n_0}-y_{n_0}|\ge1$. Therefore any constant strictly between zero and one works. Closed invariant two-sided Markov subshifts inherit this property by restriction.

Line 228 claims that $1$ itself is an expansive constant. Under the strict inequality in Definition 5.11 this is false for $k\ge2$. Two sequences differing only at coordinate zero by exactly one have distance $2^{-|n|}$ at time $n$, never greater than one. The main expansiveness claim holds with $1/2$.

For $k=1$ there are no distinct points, so every positive constant works. For $k\ge2$ the two arguments together give the exact range $(0,1)$ for the displayed metric on the full shift.
