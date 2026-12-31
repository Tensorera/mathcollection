# Chapter VI, §10 — Negating finite parameter alternatives

**Label:** Chapter VI, §10, verification of the finite negation of the parameter conditions

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex08-exercise.tex#L163)

**Status:** Solved

Write the result of elimination as $B(t)=\bigvee_j\bigwedge_k A_{jk}(t)$. Its failure is $\bigwedge_j\bigvee_k\neg A_{jk}(t)$. The negation of $p=0$ is $p\ne0$, the negation of $p\ne0$ is $p=0$, and that of $p>0$ is the disjunction $p=0$ or $-p>0$. Distribute the finitely many disjunctions over conjunctions. This expresses failure as a finite union of systems of the allowed types, each obtained by choosing a failed condition in every original alternative and resolving its negation. Therefore $B(t)$ holds for every parameter tuple exactly when none of the new finite systems has a solution. The empty conjunction and disjunction represent truth and falsehood respectively, so the statement also covers degenerate alternatives.
