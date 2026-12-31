# Lemma 29.12. — Encoding two relations by one

**Label:** Lemma 29.12.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L160)

**Status:** Solved

Let $T$ be the sole binary predicate. Define $D(x)=T(x,x)$ and $H(z)=\exists w(T(z,w)\land\neg D(w))$. Interpret $R(x,y)$ by $\exists z(\neg D(z)\land T(x,z)\land T(z,y)\land H(z))$ and $S(x,y)$ by the same formula with $\neg H(z)$. Translate connectives recursively and restrict quantifiers to $D$, choosing fresh bound variables. Denote the result by $\theta^*$. Every structure with nonempty $D$ defines a two-relation structure on $D$ by these formulas. Formula induction gives precisely the intended truth equivalence.

Conversely represent any two-relation structure by a graph. Give each original point a loop. For each true tagged edge $(R,x,y)$ or $(S,x,y)$ create a distinct unlooped node $z$ and edges $x\to z\to y$. Add one fresh unlooped sink $w$ and an edge $z\to w$ exactly for the $R$-nodes. Add no other edges. The looped domain is exactly the original set, and among possible middle nodes $H$ distinguishes exactly the $R$-nodes. Thus both relations are recovered perfectly, including coincident endpoints and pairs belonging to both relations.

Consequently $\theta$ is valid iff $(\exists x\,D(x))\to\theta^*$ is valid. The translation is recursive and uses no equality. Decidability for one binary relation would contradict 29.11.
