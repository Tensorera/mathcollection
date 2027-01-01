# Lemma 13.4. — Effective elimination of successor quantifiers

**Label:** Lemma 13.4.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s14-the-theory-of-omega-s.tex#L40)

**Status:** Solved

Every term is a numeral or an iterate $s^k x$. Ground equalities are decidable, and $s^k x=s^l x$ holds exactly when $k=l$. All other equalities can be oriented as $s^k x=t$ with $x$ absent from $t$. These are basic formulas. Boolean combinations cause no difficulty.

To eliminate $\exists x$, put the already reduced matrix into disjunctive normal form and distribute the existential over the disjunction. An identically false matrix gives $\neg(0=0)$. In each conjunction pull out the literals independent of $x$. Orient the remaining signed equations as $s^{k_i}x=t_i$, allowing negations. Put $l=\max_i k_i$. Since successor is injective, application of $s^{l-k_i}$ to both sides preserves each equation and its negation. Thus all left sides become $s^l x$.

The range of $s^l$ consists exactly of the naturals other than $0,\ldots,l-1$. Replace $s^l x$ by a new quantified variable $u$ and add $u\ne0,\ldots,u\ne l-1$. If the resulting literals on $u$ are all inequalities, finitely many excluded values cannot exhaust $\omega$. If there is a positive equality $u=r$, substitute $r$ throughout the other literals. This requires all positive right sides to agree and all negative right sides to differ from $r$. Normalize the resulting equalities by the atomic procedure above.

If no literal contained $x$, simply drop its existential quantifier because the domain is nonempty. Universal quantification follows by negation and existential elimination. Every operation is effective and the auxiliary variable disappears, so no new free variable remains.
