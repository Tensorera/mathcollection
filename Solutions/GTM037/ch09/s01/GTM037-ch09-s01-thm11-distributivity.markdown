# Theorem 9.11 (generalized distributive law)

**Label:** Theorem 9.11 (generalized distributive law)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L235)

**Status:** Solved

For arbitrary elements $a_{ij}$ and finite row lengths $n_i$, let $F_m=\prod_{i<m}n_i$ be the set of functions choosing one column from each row. We prove $\prod_{i<m}\sum_{j<n_i}a_{ij}=\sum_{f\in F_m}\prod_{i<m}a_{i,f(i)}$.

For $m=0$ the left empty product is one. There is exactly one empty choice function, whose associated empty product is also one. For the induction step multiply the identity at $m$ by $\sum_{j<n_m}a_{mj}$. Repeated binary distributivity gives the join of $(\prod_{i<m}a_{i,f(i)})a_{mj}$ over pairs $(f,j)\in F_m\times n_m$. Extending $f$ by the value $j$ at $m$ bijects these pairs with $F_{m+1}$ and gives the asserted products. If some row is empty, both sides are zero by the empty-join convention.

Apply this identity to $a_{ij}=-y_{ij}$ after De Morgan's laws. The complement of a finite join of finite products of literals is again a finite join of finite products of literals, which is the closure step needed in the proof.
