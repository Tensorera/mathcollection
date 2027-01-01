# Theorem 31.17 — The omitted branch-model argument

**Label:** Theorem 31.17. — (ii) ⇒ (i), (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L550)

**Status:** Solved

Enumerate all sentences of the expanded language as $(\Psi_\alpha)_{\alpha<m}$, allowing repetitions. Include the witness implications themselves, equations and all closed instances needed for the induction. This enlargement is possible by $m^{<m}=m$. At level $\alpha$ take the satisfiable sign choices on the first $\alpha$ sentences respecting every augmented axiom encountered. Every level is nonempty by small-fragment satisfiability and has size at most $2^{|\alpha|}<m$. Restrictions are nodes. A branch of size $m$ gives a complete set $\Xi$ of decisions containing the augmented theory. Every $<m$ subset of $\Xi$ lies in a bounded initial segment by regularity and has a model. Consequently any semantic consequence of fewer than $m$ members that is among the enumerated sentences also belongs to $\Xi$, since its negation cannot be chosen.

Take closed terms modulo $s\sim t$ iff $s=t\in\Xi$. The finite equality laws give an equivalence and congruence. Interpret functions by term formation and relations by membership of the corresponding closed atom in $\Xi$. Every term is equivalent to a name because $\exists x(x=t)$ is valid and its witness implication belongs to $\Xi$. Thus every element of the term model has a name.

For a closed instance $\theta(\bar c)$ prove $M\models\theta(\bar c)$ iff $\theta(\bar c)\in\Xi$ by formation induction. Atomic formulas follow by construction and congruence. Completeness of decisions handles negation. A conjunction of length $<m$ belongs precisely when all its constituents do, since any contrary decisions yield an unsatisfiable family of size $<m$. The disjunction case is dual. An existential block belonging to $\Xi$ has a named matrix instance there by its witness axiom. Conversely a matrix instance in $\Xi$ implies the existential sentence. All semantic tuples are represented by names, so induction proves both directions. Universals follow by negation. In line 554 the membership set must be $\Xi$, not the original $\Gamma$. Since $\Gamma\subseteq\Xi$, this model satisfies $\Gamma$, proving weak compactness.
