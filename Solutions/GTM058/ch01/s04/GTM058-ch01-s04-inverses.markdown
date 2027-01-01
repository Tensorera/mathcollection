# Chapter I, §4, embedded verification of multiplicative inverses

**Label:** Chapter I, §4, embedded verification of multiplicative inverses

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch01-s04-the-field-of-p-adic-numbers.tex#L41)

**Status:** Solved

**Source qualification.** The final sentence of line 41 needs the common class to be nonzero. For $a_i=p^i$ and $a_i'=p^{i+1}$ both sequences represent zero and have no zero terms, yet $|1/a_i-1/a_i'|_p=p^{i+1}$. Their reciprocals are not even Cauchy.

Replacing each zero term by $p^i$ changes the sequence by a null sequence, hence preserves its class and the Cauchy property. For a nonzero class the norms of its representatives' terms eventually equal a common $c>0$. Indeed the Cauchy property and a term of norm bounded away from zero arbitrarily far out force constant tail norm by the strong triangle inequality, and equivalent sequences then have the same tail norm. Thus $|1/a_i-1/a_j|_p=c^{-2}|a_i-a_j|_p$ on the tail, proving the reciprocal sequence Cauchy. Likewise $|1/a_i-1/a_i'|_p=c^{-2}|a_i-a_i'|_p\to0$. The product with the original sequence is identically one, proving existence and independence of the inverse.
