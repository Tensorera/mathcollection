# Theorem 14.5 — Recursive decidability of defined relations

**Label:** Theorem 14.5 (relations)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L101)

**Status:** Solved

A recursively axiomatizable theory has a recursively enumerable theorem set by 10.29. Given $\bar a$, compute the positive and negative numeral instances $\varphi(\bar{\mathbf a})$ and $\neg\varphi(\bar{\mathbf a})$ of the defining formula. Enumerate the theorems until one of these sentences occurs. The defining conditions ensure that at least one occurs, and consistency ensures that both cannot occur. Answer affirmatively exactly when the positive sentence occurs. This is a total recursive decision procedure for the relation.

For comparison, in the function case enumerate proofs until a sentence $\varphi(\bar{\mathbf a},\mathbf b)$ occurs. The correct value eventually occurs. If an incorrect value occurred, the uniqueness implication and the assumed distinctness of numerals would contradict consistency. Hence this search also computes the specified output.
