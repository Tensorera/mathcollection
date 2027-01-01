# Theorem 11.30. — Elimination of defined symbols

**Label:** Theorem 11.30.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L609)

**Status:** Solved

For an old or new term $t$ and a fresh output variable $z$, construct an old-language graph formula $E_t(z)$. For a variable $u$ use $u=z$. For $t=O(t_0,\ldots,t_{n-1})$, choose distinct fresh variables $y_j$ and put

$$E_t(z)=\exists\bar y\left(\bigwedge_{j<n}E_{t_j}(y_j)\wedge G_O(\bar y,z)\right),$$

where $G_O$ is $O\bar y=z$ for an old operation and the defining formula for a new operation, with capture-avoiding substitution. This also treats constants with an empty argument list. In any model of $\Gamma'$, induction forces each $y_j$ to be the corresponding argument value. The graph condition is then precisely that $z$ equals the value of $t$. Conversely these argument values witness the formula whenever that equality holds.

Translate $t=u$ by $\exists z(E_t(z)\wedge E_u(z))$. Translate a relation atom by existentially recording its argument values and asserting the old relation or its defining formula on those values. The graph property and the defining equivalences prove both directions of the atomic translation. Commute the translation with Boolean connectives and universal quantification. Induction proves equivalence under every assignment in each model of $\Gamma'$.

Fresh auxiliary variables are bound. If a defining formula omits one of its designated variables, conjoin the reflexive equality for any original free variable otherwise lost, thereby preserving the free-variable set exactly. No other free variable is introduced. With effective defining data each syntax-tree traversal, definition lookup, choice of fresh variables, simultaneous substitution and concatenation is computable. This yields the effective assertion. The source's instruction to take the first $m$ variables in the $n$-ary operation case should use $n$.
