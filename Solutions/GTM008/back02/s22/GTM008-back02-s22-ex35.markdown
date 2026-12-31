# 35.

[Problem List, Section 22](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s22-problem-list-section-22.tex#L5) · [Definition 22.6 and Theorem 22.7](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch22-the-completion-of-a-boolean-algebra.tex#L104)

**Status:** Solved

Yes, with density in the positive order as in Definition 22.6. The inclusion $i:B_0\hookrightarrow B$ is a Boolean monomorphism with dense positive image. It remains to verify preservation of every join that already exists in $B_0$.

Suppose $a=\bigvee^{B_0}S$ and let $c=\bigvee^B S$. Since $a$ is an upper bound in $B$, $c\le a$. If $c<a$, density gives $0<d\in B_0$ with $d\le a\wedge -c$. Each $s\in S$ is disjoint from $d$ and lies below $a$, so $a\wedge-d$ is an upper bound in $B_0$ strictly below $a$. This contradicts leastness. Therefore $c=a$, including the empty join.

The inclusion now satisfies every completion axiom. Uniqueness of completion in Theorem 22.7 gives the isomorphism with $B$ fixing the embedded copy of $B_0$.
