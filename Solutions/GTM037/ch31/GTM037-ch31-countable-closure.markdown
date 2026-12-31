# Theorem 31.3 — Countability of the closure and witness schedule

**Label:** Theorem 31.3. — countability of Δ

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-infinitary-extensions.tex#L112)

**Status:** Solved

Each formula has a countably branching formation tree. Its nodes are reached by finite paths of child indices, so there are at most $|\omega^{<\omega}|=\aleph_0$ subformula occurrences. From a countable collection, taking all subformulas therefore gives another countable collection. There are countably many variable and name choices for substitution, one negation-normal counterpart per formula, and countably many equations of names. Iterate these operations through $\omega$ stages and take the union. Every individual operation uses finitely many input formulas, so its arguments already occur together at a finite stage. The union is the desired countable closure.

Primitive terms are countable because each uses a symbol of finite arity and finitely many names. For the construction one may repeat each request infinitely often, including the separate requests for each countable conjunct and every universal instance. This ensures that a request is processed even if its premise first appears after its earliest enumeration.
