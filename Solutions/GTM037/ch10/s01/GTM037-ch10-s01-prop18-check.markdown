# Proposition 10.18 — Recursion on formulas

**Label:** Proposition 10.18

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L335)

**Status:** Solved

Define values successively on formulas of increasing word length. At an atomic formula use $f$. At a negation with body $\varphi$ use $g(s\varphi,\varphi)$. At a disjunction or conjunction with children $\varphi,\psi$ use respectively $h$ or $k$ on $(s\varphi,s\psi,\varphi,\psi)$. At $\forall\alpha\varphi$ use $l(s\varphi,\alpha,\varphi)$. All requested child values have already been defined because each child is shorter. Proposition 10.17 gives precisely one applicable clause and a unique list of arguments. The values belong to $A$ by the specified codomains. Taking the union of these compatible stages gives the desired function. Induction on length shows that any other function satisfying the clauses agrees at every formula.
