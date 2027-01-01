# Proposition 14.8. — Weak definitions of recursively enumerable sets

**Label:** Proposition 14.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L141)

**Status:** Solved

An inconsistent theory contains every instance of $x=x$ and also $\exists x\neg(x=x)$, contradicting $\omega$-consistency. Thus the empty set is weakly defined by $x\ne x$.

For a nonempty recursively enumerable set $A$, choose a total recursive unary function $f$ with range $A$ and a formula $F(u,v)$ syntactically defining $f$. Use $P(v)=\exists u F(u,v)$, renaming bound variables to avoid capture. If $a=f(b)$ then $F(\mathbf b,\mathbf a)$ belongs to the theory, giving $P(\mathbf a)$.

If $a\notin A$, for every natural $b$ the uniqueness clause yields $F(\mathbf b,\mathbf a)\to\mathbf a=\overline{f(b)}$. The distinct-numeral assumption therefore gives $\neg F(\mathbf b,\mathbf a)$ for every $b$. Apply $\omega$-consistency to the formula $\neg F(u,\mathbf a)$. It excludes $\exists u\neg\neg F(u,\mathbf a)$, equivalently $P(\mathbf a)$, from the theory. This proves exactly the weak definition.
