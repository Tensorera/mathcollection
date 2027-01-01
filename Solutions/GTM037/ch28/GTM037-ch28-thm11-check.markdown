# Theorem 28.11. — Bounding the number of parameter types

**Label:** Theorem 28.11.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L183)

**Status:** Solved

The printed bound in (iii), $\mathfrak n^{\mathfrak p}\le\mathfrak p$, contradicts (ii) already at $\mathfrak p=1$, since the set of formulas is infinite. The intended bound, as in 28.6(iv), is $\mathfrak n^{\mathfrak p}\le\mathfrak n$ for $0<\mathfrak p<\mathfrak m$. Here is the proof with that correction.

Enlarge $L'$ by otherwise unconstrained symbols if necessary to make its formula count exactly $\mathfrak n$, retaining consistency. Let $\Gamma$ consist of the original-language consequences of $\Gamma'$ and include these in the expanded theory. For a set $B$ of fewer than $\mathfrak m$ new names the number $\lambda$ of formulas of $L_B$ is at most $|\operatorname{Fmla}_L|+|B|<\mathfrak m$. Unary types are subsets of this formula set, so their number is at most $2^\lambda\le\mathfrak n^\lambda\le\mathfrak n$. Thus 28.6(vi) holds. The other conditions are exactly the remaining hypotheses and the corrected cardinal bound. Apply 28.6 and forget any auxiliary symbols to obtain the required model.
