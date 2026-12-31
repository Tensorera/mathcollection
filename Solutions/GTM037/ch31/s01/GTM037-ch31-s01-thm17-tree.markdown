# Theorem 31.17 — Obtaining a cofinal branch by compactness

**Label:** Theorem 31.17. — (i) ⇒ (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L466)

**Status:** Solved

Let $T$ have size $m$ and levels of size $<m$. If a node has height at least $m$, its predecessor chain already suffices. Otherwise the levels below $m$ are all nonempty, since regularity rules out covering $T$ by fewer than $m$ small levels. Introduce propositional assertions $p_t$, realized for example by unary predicates evaluated at one constant. For each level $\alpha<m$ require $\bigvee_{t\in L_\alpha}p_t$. For each incomparable pair require $\neg(p_s\land p_t)$. This is an $L_{mm}$ theory of size at most $m$.

Any $<m$ fragment mentions fewer than $m$ level requirements, whose indices are bounded below $m$ by regularity. Choose a node above those levels and make exactly its ancestors and itself true. This satisfies all required disjunctions and all incompatibility clauses. Weak compactness supplies a model of the whole theory. The true nodes form a chain meeting every level, hence a chain of cardinality $m$.
