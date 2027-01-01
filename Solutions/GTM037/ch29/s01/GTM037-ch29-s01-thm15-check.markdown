# Theorem 29.15. — Downward Löwenheim–Skolem without equality

**Label:** Theorem 29.15.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L235)

**Status:** Solved

Choose $A_0\subseteq B$ of size $\mathfrak m$ containing $C$. Given $A_i$, for every existential formula with a finite parameter tuple from $A_i$ true in $B$, choose one witness in $B$ and adjoin it to form $A_{i+1}$. At most $|\operatorname{Fmla}_L|\cdot\mathfrak m^{<\omega}=\mathfrak m$ witnesses are needed. Thus $A=\bigcup_{i<\omega}A_i$ has size exactly $\mathfrak m$. Give it the induced relations. Each finite tuple from $A$ occurs together in a stage, so every existential requirement true in $B$ over that tuple has a witness in $A$. Induction on formulas, using this fact in the existential step and restriction of relations in the atomic step, proves $A\preccurlyeq B$.
