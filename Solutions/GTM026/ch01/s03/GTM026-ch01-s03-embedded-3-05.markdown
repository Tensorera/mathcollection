# Chapter 1, Section 3, 3.5 Example.

[Source, line 43](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L43) · [Axioms 3.3](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L32)

**Status:** Solved

Write $\alpha(a)\subseteq B$ for a relation from $A$ to $B$. Its composite with $\beta:B\to\mathcal P(C)$ has value $\bigcup_{b\in\alpha(a)}\beta(b)$. For a third relation $\gamma:C\to\mathcal P(D)$, either parenthesization has value $\{d:\exists b\in\alpha(a),\ \exists c\in\beta(b),\ d\in\gamma(c)\}$. Thus composition is associative.

The map $\eta_B$ sends $b$ to $\{b\}$, so composing on the right takes the union of the singletons belonging to $\alpha(a)$ and returns $\alpha(a)$. For an ordinary function $f:A\to B$, the relation $f^\Delta$ has value $\{f(a)\}$. Its composite with $\beta$ has value $\beta(f(a))$, giving the remaining axiom. These arguments also apply to empty fibers and empty sets.
