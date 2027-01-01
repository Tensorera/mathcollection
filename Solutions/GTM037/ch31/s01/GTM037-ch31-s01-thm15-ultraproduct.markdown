# Theorem 31.15 — Compactness and complete ultrafilter extension

**Label:** Theorem 31.15. — (iv) ⇒ (i) ⇒ (iv)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L420)

**Status:** Solved

Assume (iv). The singular-cardinal grouping argument applied to the co-small filter on $m^+$ shows $m$ is regular, since otherwise (iv) would make $m^+$ measurable. Given a theory $\Gamma$ whose $<m$ fragments have models, index chosen models $A_s$ by $s\in[\Gamma]^{<m}$. The cones $\{t:s\subseteq t\}$ generate a proper $m$-complete filter because fewer than $m$ such requirements combine by union into one small fragment. Extend it by (iv) to an $m$-complete ultrafilter $U$.

The ultraproduct induction extends to $L_{mm}$. A conjunction of fewer than $m$ formulas has coordinate truth set the intersection of their truth sets, which belongs to $U$ exactly when all do. Negation gives the disjunction case. For an existential block of length $<m$, choose a whole tuple of witnesses at each successful coordinate and arbitrary entries elsewhere. Its coordinate functions give product witnesses by induction. Conversely product witnesses imply coordinate success on a large set by the same induction. Thus every sentence of $\Gamma$ holds in the ultraproduct, proving (i).

Conversely assume (i). For a proper $m$-complete filter $F$ on $\mathcal P(X)$ name every subset by a predicate $P_a$, take the full $L_{mm}$ theory of $(X,(a)_{a\subseteq X})$, and add $P_a(c)$ for $a\in F$. Every small fragment is realized by choosing $c$ in the intersection of its fewer than $m$ requirements. In a model of the full theory put $U=\{a:P_a(c)\}$. The original structure satisfies the predicate identities for complements, inclusions, the empty set and all intersections of fewer than $m$ sets. These identities transfer and show that $U$ is a proper $m$-complete ultrafilter extending $F$.
