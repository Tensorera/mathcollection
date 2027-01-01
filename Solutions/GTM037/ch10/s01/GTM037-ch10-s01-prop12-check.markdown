# Proposition 10.12 — Unique readability of terms

**Label:** Proposition 10.12

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L251)

**Status:** Solved

The class of nonempty expressions satisfies the term closure rules. So does the class consisting of singleton variables and expressions made by prefixing an operation to exactly its arity many terms. This proves (i) and (ii) by least closure.

For (iii), start with one pending term position. Reading a variable fills one position, and reading an operation of arity $r$ fills one and creates $r$, changing the count by $r-1$. Induction on the construction shows that a term ends with count zero and every proper prefix has positive count. Indeed after an operation, each successive argument consumes exactly one pending position and cannot finish it prematurely. Thus no proper prefix is a term.

For (iv), equality of the first symbols gives the same operation and arity. The two first arguments are prefixes of the remaining word, hence one is a prefix of the other. By (iii) they are equal. Cancel them and repeat for each argument. This proves equality of the argument lists, including the nullary case.
