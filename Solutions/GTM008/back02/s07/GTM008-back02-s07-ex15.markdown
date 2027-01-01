# 15.

[Problem List, Section 7](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s07-problem-list-section-7.tex#L19) · [Definitions 7.35 and 7.37](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch07-relative-constructibility.tex#L902)

**Status:** Solved

Let $H=M\cup\operatorname{TC}(K)$, where the transitive closure includes every member of $K$. For a class parameter take the union of the finite iterates beginning with $K$ and successively taking unions. Then $H$ is transitive and contains $K$ as a subclass. Retain $M$ as a separate predicate so that adding the transitive closure does not erase its identity.

Start with $C_0=\varnothing$. At stage $\alpha$ use the structure with universe $C_\alpha$, membership and the three traces of $H,M,K$. Put

```math
C_{\alpha+1}=\operatorname{Def}(C_\alpha,\in,H\cap C_\alpha,M\cap C_\alpha,K\cap C_\alpha)\cup(H\cap R(\alpha+1)).
```

At limits take unions and define $M[K]=\bigcup_\alpha C_\alpha$. This uses the same class and rank-segment conventions as Definition 7.35. Inductively $H\cap R(\alpha)\subseteq C_\alpha\subseteq R(\alpha)$ and each stage is transitive. Indeed elements of the injected segment lie in the preceding segment, while definable subsets have all elements in the preceding stage. Earlier elements persist because each is definable as a subset of that transitive stage using itself as parameter. The finite list of predicates admits the same reflection and ZF construction as in Theorem 7.36.

The union contains $M$ and every element of $K$. If $K$ is a set, once all its elements are present its predicate defines $K$ itself at the next stage. If $K\subseteq M$, transitivity gives $H=M$ and the repeated predicate is redundant, recovering the original definition.
