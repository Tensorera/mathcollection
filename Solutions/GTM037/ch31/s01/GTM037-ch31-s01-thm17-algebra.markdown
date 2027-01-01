# Theorem 31.17 — From branches to complete ultrafilters

**Label:** Theorem 31.17. — (ii) ⇒ (iii) ⇒ (iv)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L492)

**Status:** Solved

Enumerate the nontrivial algebra as $(a_\beta)_{\beta<m}$, allowing repetitions. At level $\alpha<m$ take sign choices $g(\beta)\in\{a_\beta,\neg a_\beta\}$ for $\beta<\alpha$ with nonzero meet, ordered by extension. The subscript in the choice set must be $\beta$. Distributivity applied to the meet of $a_\beta\vee\neg a_\beta$ gives a nonzero choice at every level. Each level has size at most $2^{|\alpha|}<m$. The tree property produces a branch of length $m$.

Its union selects signs for every element. Any fewer than $m$ selected signs already occur together at a bounded level by regularity, so their meet is nonzero. The selected elements consequently form a proper ultrafilter. In detail, incompatible signs cannot both be chosen, a selected element forces all larger elements to be selected, and rejection of the meet of fewer than $m$ selected elements would give a zero meet with its chosen complement. This proves (iii).

For (iv) quotient the field of sets by agreement modulo the given proper complete filter. The quotient map preserves $<m$ joins and meets by completeness, and distributivity passes to the quotient since $p^n<m$ for $p,n<m$ by strong inaccessibility. Its size is at most $m$ and it is nontrivial. Pull back the ultrafilter provided by (iii). The pullback is $m$-complete and contains the original filter.
