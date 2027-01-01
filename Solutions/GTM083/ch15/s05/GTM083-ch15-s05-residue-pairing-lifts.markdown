# §15.5. Adjoints

**Label:** Section 15.5, independence of lifts in the residue pairing

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch15-s05-adjoints.tex#L247)

## Solution

Set $S=T-\pi$. Since $\pi\in p\mathbb Z_p$, translation identifies $\Lambda$ with $\mathbb Z_p[[S]]$. Every member of $\Lambda[1/S]$ has a Laurent expansion in $S$ with integral coefficients and only finitely many negative terms. As $f(\pi)\ne0$, the inverse $1/f$ belongs to $\mathbb Q_p[[S]]$. Thus the coefficient of $S^{-1}$ in $abc/f$ is well-defined.

Replacing $a$ by $a+fu$ changes the fraction by $ubc$, a member of $\Lambda[1/S]$ whose residue is integral. Its image modulo $\mathbb Z_p$ is therefore zero. Replacing $b$ by $b+fv$ gives the same argument with $avc$. Replacing the lift $c$ by $c+w$ for $w\in\Lambda$ changes the fraction by $abw/f\in\mathbb Q_p[[S]]$, which has zero residue even before reduction.

Finally the expression is additive in each argument and balanced in $b,c$ because $a(rb)c/f=ab(rc)/f$ for $r\in\Lambda$. It consequently descends to the stated tensor product and defines a bilinear pairing independent of all lifts.
