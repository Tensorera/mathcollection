# Proposition 11.45. — Satisfaction under interpretations

**Label:** Proposition 11.45.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L928)

**Status:** Solved

Let $D=\{b\in B:\mathfrak B\models\chi[b]\}$. Conditions (i) and (ii) of 11.43 make it nonempty and closed under the interpreting operations. Let $M$ be the interpreted structure. An $m$-ary relation of $M$ is the relation defined by $R_{\mathbf R}$ in $\mathfrak B$ restricted to $D^m$. This is the dimensionally correct reading of the restriction at line 916.

For assignments $x\in D^\omega$, induction on terms gives $t^M(x)=(t^{\mathfrak A})^{\mathfrak B}(x)$. Variables agree by their indices, and the operation step uses the interpreting function on the already equal argument values. Equality atoms therefore transfer. A relation atom transfers by the definition of its interpreted relation and the substitution identity for its defining formula. This identity applies because the translation uses capture-avoiding simultaneous substitution.

Negation and both binary connectives preserve the equivalence. For $\forall v_i\psi$, truth in $M$ means that $\psi$ holds at every $x_a^i$ with $a\in D$. By induction this means that its translation holds in $\mathfrak B$ under exactly those modifications for which $\chi(a)$ holds. That is the truth condition of $\forall v_i'(\chi(v_i')\to\psi^{\mathfrak A})$ in $\mathfrak B$. Thus the satisfaction equivalence holds for every formula.
