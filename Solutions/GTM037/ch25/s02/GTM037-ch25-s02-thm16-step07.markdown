# Theorem 25.16, step (7) — The next extension

**Label:** (7)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s02-universal-existential-sentences.tex#L71)

**Status:** Solved

Take $\Delta'=\operatorname{Th}(B_{2n+1})$ in the original language and $\Gamma'$ the universal diagram of $B_{2n+2}$ with names. If their union were inconsistent, a finite conjunction of diagram sentences, written $\forall\bar y\,\theta(\bar c,\bar y)$, would be refuted by $\Delta'$. Generalizing the fresh names gives $\forall\bar x\exists\bar y\,\neg\theta(\bar x,\bar y)$ true in $B_{2n+1}$ and false in $B_{2n+2}$. Elementarity makes it false in $B_{2n}$, contradicting the downward transfer of universal-existential truth from $B_{2n+1}$.

A model of the union contains a named copy of $B_{2n+2}$ because the diagram includes all literals. Rename this copy to obtain $B_{2n+3}\equiv B_{2n+1}$. If a universal-existential formula with old parameters fails in $B_{2n+2}$, choose its offending universal tuple. The resulting universally quantified negated matrix belongs to the diagram, hence witnesses failure in $B_{2n+3}$. This proves the asserted transfer in (6), where the final structure symbol should be $B_{2n+3}$.
