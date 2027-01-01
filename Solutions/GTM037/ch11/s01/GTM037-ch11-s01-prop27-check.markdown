# Proposition 11.27. — Effectiveness of relational translation

**Label:** Proposition 11.27.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L521)

**Status:** Solved

Test whether $m$ is an old-language formula code by 10.15. If it is not, return zero. Otherwise parse the unique finite syntax tree. Old relation and variable codes are unchanged, and the assumed partial recursive map for $T$ halts on each encountered operation symbol. At each step the first required fresh variables are computable by scanning the finite word and testing variable indices.

For an equation $t=v_i$, retain variable equations, replace a constant by its unary graph predicate, and for a positive-arity operation recursively translate its argument equations with fresh output variables. Combine them with the graph predicate and existentially bind the fresh variables. For a general equation use a fresh common output variable and translate both sides. For an old relation applied to nonvariable arguments introduce fresh variables recording their values, translate the corresponding equations, and conjoin the old relation on those variables. Relations on variables alone are retained. Translate the Boolean connectives and quantifiers recursively.

The recursion terminates because equations for composite terms call equations on proper subterms, and the remaining formula recursion descends to children. Coding the finite output is recursive by concatenation. This proves total recursiveness with the stipulated zero default.

The input clause at line 528 should refer to $\mathrm{Fmla}_{\mathcal L}$. The positive-arity clause in 11.26(ii) must include unary operations, so its printed $m>1$ should be $m\ge1$.
