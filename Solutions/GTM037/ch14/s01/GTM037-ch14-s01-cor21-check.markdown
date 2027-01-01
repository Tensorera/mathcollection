# Corollary 14.21. — Weak definitions in R, Q and P

**Label:** Corollary 14.21.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L551)

**Status:** Solved

Let $T$ be any of $R,Q,P$. It is recursively axiomatizable, so 14.6 makes every weakly syntactically definable relation recursively enumerable.

Conversely write an r.e. relation $A$ as $A(\bar x)\leftrightarrow\exists t\,B(\bar x,t)$ with recursive $B$. By 14.20 and 14.2 a formula $\theta$ syntactically defines $B$ in $T$. If $A(\bar a)$ holds, a standard witness supplies a proof of $\exists t\theta(\bar{\mathbf a},t)$. If it fails, all the negated numeral instances are theorems of $T$. Its $\omega$-consistency excludes the existential sentence. This proves the weak definition in each theory. The use of $\omega$-consistency is important because mere inclusion of theories would not preserve the nonprovability half of a weak definition.
