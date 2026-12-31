# Theorem 30.5 — Checking the seven coding relations

**Label:** Theorem 30.5. — recursive coding relations

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-monadic-second-order-logic.tex#L59)

**Status:** Solved

Decode the input strings, rejecting ill-formed codes. Parsing and computing free-variable sets decide sentencehood. To decide true ground equality, check the outer equality sign and evaluate both finite term trees using zero, successor, addition and multiplication. To decide the negation, conjunction, disjunction and universal-construction relations, inspect the root constructor and compare its immediate subtrees and any variable index to the supplied codes. For substitution check the free-variable restriction, construct the specified numeral, replace the free occurrences by tree recursion and compare the output code. Each procedure terminates on all inputs, proving recursiveness and hence arithmetic definability.

The disjunction constructor must test $\vee$ even if the conjunction test is repeated in the transcription. In the final display the negation branch needs $\exists u(\varphi_2(u,z)\land\neg P(u))$. Bind $z$ only within the compositional clauses and use a separate free input $x$. A correct outer formula is $\operatorname{Sent}(x)\land\forall P(\operatorname{Sat}(P)\to P(x))$, where $\operatorname{Sat}$ imposes all five biconditionals. Existence and uniqueness on sentence codes justify this universal version.
