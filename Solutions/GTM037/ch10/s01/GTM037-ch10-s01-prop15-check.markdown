# Proposition 10.15. — Verification of formula coding

**Label:** Proposition 10.15.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L287)

**Status:** Solved

For a valid nonempty expression code $x$ of length $N$ use $B=p_N^{xN}$. Each subformula and argument term is a contiguous substring and therefore has code at most $x$. There are at most $N$ formula nodes. A postorder list of their codes and any list of argument codes can each be encoded by consecutive positive prime exponents in a number at most $B$.

Search for a list of at most $N$ entries ending in $x$, requiring each entry to have one of the following forms, with concatenation interpreted on codes.

1. Equality followed by two term codes.
2. A relation symbol followed by a list of term codes of exactly its relation arity, allowing an empty list if appropriate.
3. Negation followed by an earlier formula.
4. Disjunction followed by two earlier formulas.
5. Conjunction followed by two earlier formulas.
6. The universal quantifier, a variable symbol and an earlier formula.

Use 10.10 for term codes, and the recursive symbol-range and arity tests of 10.2. All argument codes can be bounded by $x$ and their lists by $B$. Every successful list consists of formulas by induction on its entries. Conversely every formula supplies a successful list by its construction tree. This proves recursiveness.

The printed relation clause must use the relation arity function, the same symbol code $k$ in the concatenation, and coded terms. The quantifier clause must use a variable symbol code. The length-based bound also avoids the one-symbol failure of the printed last-index bound.
