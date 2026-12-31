# Theorem 6.20

**Label:** Theorem 6.20

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s06-examples.tex#L8-L22)

The normalized left Haar probability $m$ is invariant under $T(x)=ax$. Every nonempty open set has positive $m$-measure, since finitely many left translates cover the compact group. If $T$ is uniquely ergodic, its unique probability must therefore be $m$, and Theorem 6.17 implies minimality.

Conversely suppose $T$ is minimal. The powers $a^n$ for integer $n$ are dense by Theorem 5.4. Let $\mu$ be any $T$-invariant probability. Invertibility gives $\int f(a^nx)\,d\mu(x)=\int f(x)\,d\mu(x)$ for every integer $n$. Given $b\in G$ choose $a^{n_j}\to b$. Continuity of multiplication and bounded convergence for $f\in C(G)$ give $\int f(bx)\,d\mu(x)=\int f(x)\,d\mu(x)$. Thus $\mu$ is invariant under all left translations by Theorem 6.2. Uniqueness of normalized Haar measure gives $\mu=m$. The final uniqueness assertion applies under the equivalent minimality and unique-ergodicity conditions.
