# Proposition 11.34. — Existence of a Skolem expansion

**Label:** Proposition 11.34.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L689)

**Status:** Solved

Start with $\mathcal L_0=\mathcal L$. Given $\mathcal L_n$, form the set of all its existential formulas. For each such formula $\theta$ introduce a distinct new operation symbol $S^n_\theta$ of arity $|\mathrm{Fv}(\theta)|$. Fresh symbols may be realized by tagged copies of the formulas chosen disjoint from the accumulated alphabet, using tags of sufficiently high rank. A sentence contributes a nullary operation symbol. Retain every old symbol and rank. This gives a primitive Skolem expansion $\mathcal L_{n+1}$ by definition.

The union of the increasing sequence of alphabets has a well-defined rank function because each stage preserves all earlier ranks. Its variables, logical symbols and relation symbols are the original ones. The resulting language, with the constructed sequence of stages, satisfies 11.33 and is a Skolem expansion.
