# 23.1.3. Theorem.

**Label:** 23.1.3. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s23-ss23-nilpotency-of-associative-and-lie-algebras.tex#L52)

**Status:** Solved

If $L=0$ the envelope is zero. Otherwise take finitely many Lie generators and let $n$ be the Lie vanishing length. List all nonzero formal generating commutators of weights below $n$ as $c_1,\ldots,c_r$, retaining their expressions to specify weights $w_i$. Their values span $L$ by bilinearity and nilpotency. Choose positive integers $n_i$ with $c_i^{n_i}=0$ associatively.

In any product of the $c_i$, replace a descending adjacent pair by $c_ic_j=c_jc_i+[c_i,c_j]$. The swapped word has fewer inversions and the commutator term has smaller length, or vanishes. Every surviving term has unchanged total weight. Induction on length and inversion count therefore expresses the word as a linear combination of ordered monomials of the same weight. A nonzero ordered monomial has exponents at most $n_i-1$, so its weight is at most $W=\sum_iw_i(n_i-1)$.

Every element of the concrete envelope is a linear combination of nonempty words in the $c_i$. A product of $W+1$ such elements expands into words of weight at least $W+1$ and hence vanishes. Thus the envelope is nilpotent. Since $w_i<n$, this also implies the stated bound $n\sum_i n_i$.
