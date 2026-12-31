# Theorem 30.11 — Satisfaction for coded finite sets

**Label:** Theorem 30.11. — (1)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L306)

**Status:** Solved

Suppose each finite-set parameter $Y_i$ is the section $\{a:S(u_i,b_i,a)\}$ of an admissible pair $R(u_i,b_i)$. Assign its two code variables $u_i,b_i$ and keep the same individual assignment. Ordinary terms have unchanged values in the reduct, proving agreement for ordinary atoms. The atom $F_i t$ holds precisely when its value belongs to $Y_i$, which is exactly $S(u_i,b_i,t)$. Boolean combinations preserve agreement. Individual quantification ranges over the same universe on both sides, so induction applies to all individual updates.

For $\forall F_i\psi$, every admissible pair encodes a finite subset and every finite subset has an admissible pair. Consequently testing the translated matrix for every pair satisfying $R$ is equivalent by induction to testing the original matrix for every finite subset. Multiple codes for one set cause no problem since the induction hypothesis depends only on the section. This proves (1), including existential quantification by negation.
