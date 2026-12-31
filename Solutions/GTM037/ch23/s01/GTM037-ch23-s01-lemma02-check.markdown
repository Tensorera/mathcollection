# Lemma 23.2. — Partitioning factor formulas

**Label:** Lemma 23.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L47)

**Status:** Solved

For every $r\subseteq\{0,\ldots,m\}$ form $\theta_r=\bigwedge_{j\in r}\psi_j\land\bigwedge_{j\notin r}\neg\psi_j$. These formulas express all possible truth patterns. Exactly one holds at any coordinate under any assignment, so they are partitioning. Every original factor formula occurs in the construction, preserving the union of their free-variable sets.

Introduce Boolean variables $u_r$ and in $\varphi$ simultaneously replace $v_j$ by $\bigvee_{r\ni j}u_r$, using Boolean join and first renaming bound variables to avoid capture. Call the resulting formula $\chi$. For each assignment $f$, a coordinate belongs to $K_{\psi_j}(f)$ exactly when its unique truth pattern contains $j$. Hence $K_{\psi_j}(f)=\bigcup_{r\ni j}K_{\theta_r}(f)$. Boolean substitution now gives the required equivalence between the two index formulas. Enumeration of the finitely many subsets and syntactic substitution are effective.
