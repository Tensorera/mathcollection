# Theorem 31.17 — Building the witness expansion

**Label:** Theorem 31.17. — (ii) ⇒ (i), expansion by witnesses

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L534)

**Status:** Solved

Let $\Gamma$ have size at most $m$ with all $<m$ fragments satisfiable. Restrict to its occurring signature, of size at most $m$. A single $L_{mm}$ formula has fewer than $m$ nodes by formation induction and regularity. The union of the subformula sets thus has size at most $m$. Strong inaccessibility gives $m^{<m}=m$. Indeed each function of length $<m$ into $m$ has bounded range and, for fixed smaller range and length, there are fewer than $m$ functions by the strong-limit bound.

Adjoin $m$ fresh names and enumerate all existential-block sentences of the expanded language, including those obtained by closing matrices with names. There are at most $m$ formulas since their well-founded syntactic trees of size $<m$ can be coded by fewer than $m$ symbols and relations on a set of size $<m$. Include negation and existential forms of universal failures. For the sentence $\exists\bar x\theta$ at stage $\alpha$ choose a tuple of distinct names of the same length, avoiding all names occurring in this sentence, all earlier sentences and all earlier witness tuples. Fewer than $m$ names are forbidden by regularity. The current sentence must also be excluded, which the displayed forbidden set omits. Add $\exists\bar x\theta\to\theta(\bar d_\alpha)$.

Any model of a small fragment of $\Gamma$ expands to satisfy every witness implication. At stage $\alpha$ assign arbitrary values to any unassigned parameter names of the current sentence. Its truth is now fixed. If true, choose a realizing tuple for the fresh witness names, and otherwise give them arbitrary values. Future stages leave these interpretations unchanged. After the recursion assign any remaining names arbitrarily. Thus every $<m$ fragment of the augmented theory is satisfiable.
