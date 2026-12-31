# Proposition 28.2. — Simultaneous realization in countably many variables

**Label:** Proposition 28.2.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L16)

**Status:** Solved

(ii) implies (i) by considering only formulas with free variable $v_0$. Conversely fix $X$ of size below $\mathfrak m$ and a finitely realizable $\Delta$ as in (ii). Choose $a_i$ successively, maintaining that every finite conjunction from $\Delta$ has a realization extending the chosen initial segment. This holds initially by hypothesis.

At stage $i$, for every finite $D\subseteq\Delta$ substitute the chosen $a_j$ for free $v_j$ with $j<i$ in $\bigwedge D$, and existentially quantify all remaining free variables except $v_i$. These unary requirements are finitely realizable, since the requirement for the union of finitely many $D$ implies each of theirs and the induction invariant supplies a witness. Their parameters lie in $X\cup\{a_j:j<i\}$, still of size below the infinite cardinal $\mathfrak m$. By (i) a single $a_i$ realizes them, maintaining the invariant. Each formula uses finitely many free variables, so once all of them have been chosen the invariant ensures its truth. The resulting sequence realizes $\Delta$.
