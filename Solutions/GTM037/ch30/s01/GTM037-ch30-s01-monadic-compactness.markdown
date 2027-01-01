# Monadic logic — Two failures of first-order model theory

**Label:** Monadic second-order logic — compactness and downward Löwenheim–Skolem

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-monadic-second-order-logic.tex#L68)

**Status:** Solved

Adjoin $c$ and all $c\ne\bar n$ to $Q^m$. Every finite fragment holds in standard arithmetic by choosing an unused numeral for $c$. Every element of a full model of $Q^m$ is a numeral value by monadic induction, so the full set is inconsistent.

For the downward theorem use the ordered-field axioms and $\forall P((\exists x P(x)\land\exists b U(P,b))\to\exists b(U(P,b)\land\forall c(U(P,c)\to b\le c)))$, where $U(P,b)$ abbreviates $\forall x(P(x)\to x\le b)$. The printed strict upper bound fails even for $P=\{0\}$, since every positive bound has a smaller positive bound. The corrected sentence holds in the reals. In any model, for every real $r$ take the supremum of the embedded rationals less than $r$. These sets are nonempty and bounded by rational numbers. For $r<s$ choose rationals $r<p<q<s$. The first supremum is at most $p$ and the second at least $q$, giving an injection of the reals into the model. Thus no countable model exists in this finite language.
