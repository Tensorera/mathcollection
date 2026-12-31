# Chapter 9 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L296-L302)

**Status:** Solved

For finite $\mu$ let $s$ be the supremum of the measures of finite unions of members of $\mathcal C$, including the empty union. Choose such unions $U_n$ with measures tending to $s$ and put $S=\bigcup_nU_n$. The successive finite unions increase to $S$ and have measures at most $s$, so $\mu(S)=s$. For every $C\in\mathcal C$ the same finite unions with $C$ adjoined show $\mu(S\cup C)\le s$. Finiteness gives $\mu(C\setminus S)=0$. If $T$ is another upper bound modulo null sets, $S\setminus T$ is contained in a countable union of null differences of members of $\mathcal C$ from $T$. This proves minimality, including the empty-family case.

For a direct sum choose on each carrier $X_\gamma$ a supremum $S_\gamma$ of the family $\{C\cap X_\gamma:C\in\mathcal C\}$. The union $S=\bigcup_\gamma S_\gamma$ is measurable by the componentwise definition. Each $C\setminus S$ has zero measure on every component, so its indexed sum is zero. Any other upper bound restricts to an upper bound on each component, making every component of $S\setminus T$ null. Its indexed sum is again zero. Thus $S$ is the required supremum for an arbitrary index family.
