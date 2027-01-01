# Chapter 8 · Example E.

**Label:** Example E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L318-L361)

**Status:** Solved

For $a\le b$ the intervals $(a-1/n,b+1/n)$ decrease to $[a,b]$ and the first has finite measure. Continuity from above and (4) give $\mu_f([a,b])=f(b+)-f(a-)$. Indeed, the left limits at points decreasing to $b$ tend to $f(b+)$ by monotonicity, and the analogous assertion holds at $a$. Taking $a=b=t$ gives the jump $f(t+)-f(t-)$, which vanishes exactly at continuity points since $f(t- )\le f(t)\le f(t+)$. Subtracting the mass at $a$ for $a<b$ gives $\mu_f((a,b])=f(b+)-f(a+)$.

Agreement on the dense set of continuity points gives agreement of both one-sided limits everywhere by taking sequences from that set. Thus right normalization preserves the measure, by uniqueness on open intervals. For constant extension from $[a,b]$, the same jump calculation gives endpoint masses $f(a+)-f(a)$ and $f(b)-f(b-)$ when $a<b$. The exterior rays have measure zero by exhaustion by bounded open intervals. The open subintervals and endpoint singletons determine the restriction by uniqueness on their intersection-closed family augmented by the empty set. After right normalization in the interior, $\mu_f([a,t])=f(t)-f(a)$ for $a<t\le b$, and subtraction yields the stated half-open formula. This recovers all values relative to $f(a)$. A degenerate interval gives a constant extension and zero measure.
