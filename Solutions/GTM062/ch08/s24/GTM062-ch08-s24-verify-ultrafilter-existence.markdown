# 24.1. Extension to an ultrafilter.

**Label:** 24.1. Extension to an ultrafilter.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-algebraic-systems.tex#L10)

**Status:** Solved

Order the proper filters containing a given proper filter $\mathcal F$ by inclusion. This partially ordered set is nonempty. The union of a nonempty chain of these filters still contains $\mathcal F$ and excludes the empty set. Upward closure holds in the member containing a given set. Two members of the union belong together to one filter in the chain, so their intersection also belongs to the union. The empty chain has $\mathcal F$ as an upper bound. Zorn's lemma supplies a maximal member, which is an ultrafilter on $I$ because any larger proper filter would still contain $\mathcal F$.

The principal example at $i\in I$ is $\{X\subseteq I:i\in X\}$, which decides every subset and its complement. The historical remark about construction without Zorn's lemma should not be read as a proof that the full axiom of choice is necessary. The ultrafilter lemma is a weaker choice principle sufficient for this assertion.
