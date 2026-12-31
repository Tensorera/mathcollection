# Lemma 26.23. — The finite discrepancy case

**Label:** Lemma 26.23.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L708)

**Status:** Solved

Read the malformed comparison as $L\not\subseteq L_{fo}$. If $L\not\subseteq_{\inf}L_{fo}$, apply 26.22. Otherwise choose an $L$-elementary class $M$ with no first-order defining sentence and a first-order sentence $\sigma$ agreeing with it on infinite structures. The symmetric difference $D=M\mathbin{\triangle}\operatorname{Mod}\sigma$ is $L$-elementary by Boolean closure and consists entirely of finite structures.

The sizes in $D$ are unbounded. If bounded, the finite relational signature gives only finitely many isomorphism types of those sizes. Each type is specified by a sentence listing distinct elements, exhausting the domain and giving its complete relation table. A finite disjunction would define $D$, and taking its symmetric difference with $\sigma$ would define $M$ in first-order logic.

Expand by a fresh unary $P$ and impose membership of the old reduct in $D$ together with $\exists x\,P(x)$. The resulting class is $L$-elementary. Its reduct to $P$ is projective and always has finite nonempty $P$. For each $n>0$ select a member of $D$ of size at least $n$ and mark exactly $n$ elements. This gives the required countable witness, with countable here including finite structures.
