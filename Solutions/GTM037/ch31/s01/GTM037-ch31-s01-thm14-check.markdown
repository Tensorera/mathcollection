# Theorem 31.14 — Ulam’s inaccessibility argument

**Label:** Theorem 31.14

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L267)

**Status:** Solved

Let $U=\{X\subseteq m:\mu(X)=1\}$. The partition of $m$ into a set and its complement shows that exactly one belongs to $U$. Monotonicity follows by decomposing a larger set into a subset and its difference. A union of fewer than $m$ null sets is null, since one can make the family disjoint by removing earlier sets and then apply (iii). Thus $U$ is an $m$-complete ultrafilter. Every set of size $<m$ is null as a union of that many singletons.

If $\operatorname{cf}(m)<m$, a cofinal sequence of smaller initial segments covers $m$ by fewer than $m$ null sets, a contradiction. Thus $m$ is regular. If $2^n\ge m$ for $n<m$, choose distinct binary functions $f_\gamma:n\to2$ for $\gamma<m$. At coordinate $i<n$, exactly one fiber $\{\gamma:f_\gamma(i)=e_i\}$ belongs to $U$. Their intersection belongs to $U$ by completeness but contains at most one index by distinctness of the functions. This contradicts the singleton condition. Thus $m$ is a strong limit as well as regular, proving strong inaccessibility in the chapter’s convention.
