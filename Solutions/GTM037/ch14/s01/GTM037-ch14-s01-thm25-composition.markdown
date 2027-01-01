# Theorem 14.25 — Finite witnesses for composition

**Label:** Theorem 14.25 (V), condition 14.22(i)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L788)

**Status:** Solved

Let $h(\bar x)=f(g_0(\bar x),\ldots,g_{m-1}(\bar x))$ and fix a finite input tuple $\bar a$. Put $b_i=g_i(\bar a)$ and $d=f(\bar b)$. For each $i<m$ choose a finite model $B_i$ of $\psi_i$ having input predicate sizes $a_0,\ldots,a_{n-1}$. Its output has size $b_i$ by spectral correctness. Choose a finite model $B_m$ of $\psi_m$ with input sizes $b_i$ and output size $d$.

Take disjoint tagged copies of these models. Form a finite ambient domain containing their union and additional finite sets $X_k$ of sizes $a_k$ and $Z$ of size $d$. Interpret the distinguished global input predicates by $X_k$ and output by $Z$. Interpret the domain predicate of the $i$th syntactical structure by the copy of $B_i$, and each private relation symbol there by the corresponding relation of that copy, empty outside its appropriate Cartesian power. Since the symbol families are disjoint, these assignments do not interfere. Each domain is nonempty. The satisfaction theorem 11.45 gives (8), and the containment of the private unary predicates in their designated domains gives (9).

For every $i<m$ and $k<n$ choose a bijection from $X_k$ to the $k$th input predicate of $B_i$. Interpret the graph symbols in (10) by these bijections. For each $i<m$ choose a bijection from the output of $B_i$ to the $i$th input of $B_m$, possible since both have size $b_i$. These give (11). Finally choose a bijection from the output of $B_m$ to $Z$, giving (12). Empty sets use the empty bijection. All other symbols may be empty.

The resulting finite model satisfies the full conjunction and has exactly the requested global input cardinalities. This establishes the existence clause left to the reader. Conversely the same bijections in an arbitrary model with finite inputs force the intermediate and final cardinalities successively, giving $|Z|=d$.
