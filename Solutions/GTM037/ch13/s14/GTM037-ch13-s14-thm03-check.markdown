# Theorem 13.3 — Disjunctive normal form

**Label:** Theorem 13.3

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s14-the-theory-of-omega-s.tex#L13)

**Status:** Solved

Choose a finite Boolean construction of $\varphi$ from members of $\Gamma$, and list its distinct generating formulas as $A_0,\ldots,A_m$. Regard them temporarily as propositional letters. For each assignment $e\in2^{m+1}$ making the resulting Boolean expression true, form the conjunction $D_e$ whose $j$th conjunct is $A_j$ when $e(j)=1$ and $\neg A_j$ otherwise.

The list of such assignments is nonempty. Indeed, since $\neg\varphi$ is not a tautology, some truth valuation makes $\varphi$ true, and its values on the generators supply one of the assignments. Enumerate the satisfying assignments as $e_0,\ldots,e_p$ and set $\psi_{ij}$ equal to the indicated signed occurrence of $A_j$ in $D_{e_i}$.

Under every valuation exactly one full conjunction of signs agrees with its generator values. That conjunction occurs in the displayed disjunction precisely when the Boolean expression evaluates to true. Thus $\varphi\leftrightarrow\bigvee_{i\le p}\bigwedge_{j\le m}\psi_{ij}$ is a tautology and hence valid. The construction gives the required rectangular domain and the asserted form of every entry. Dependencies among the actual generating formulas cause no difficulty because the Boolean identity holds for all assignments.
