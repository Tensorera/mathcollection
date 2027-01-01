# Proposition 10.22. — Bounded tautology test

**Label:** Proposition 10.22.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L424)

**Status:** Solved

First reject $m$ unless it codes a formula, and let $N$ be its word length. Use 10.21 to list all distinct subformula codes by testing numbers at most $m$. This bound suffices since shifting a substring to the initial primes never increases its code. There are at most $N$ distinct subformulas. Sort by increasing length, breaking ties by code. The root is last and every proper child precedes its parent.

For a list of length $r$ enumerate the $2^r$ bit assignments. Check for every negation that its bit is the complement of its body's bit, and for every disjunction and conjunction that its bit is respectively the maximum and minimum of its children's bits. Leave atoms and universal formulas unrestricted. Accept exactly when every assignment satisfying these tests assigns the root $1$. Distinct subformulas occur only once, so repeated occurrences necessarily receive equal values.

By 10.20 these are exactly the assignments relevant to tautologicity. For an explicit prime-code bound the subformula list needs at most $p_N^{mN}$ and a table with bits encoded as exponents $1,2$ needs at most $p_N^{2N}$. These bounds avoid any ambiguous last-index notation and zero exponents in the printed test. All loops are bounded and all syntactic tests recursive.
