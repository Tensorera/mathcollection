# Chapter 12 · Completeness of the operator space

**Label:** Is the normed space $\mathcal{L}(\mathcal{E},\mathcal{F})$ complete?

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L518-L566)

**Status:** Solved

For bounded $S,T$ the inequalities $\|(S+T)x\|\le(\|S\|+\|T\|)\|x\|$ and $\|(aS)x\|=|a|\|Sx\|$ give closure under linear combinations, subadditivity of the operator norm and its absolute homogeneity, using the unit-ball supremum for equality. Norm zero forces $Sx=0$ for every $x$. Thus the operator space is normed.

If $F$ is complete and $T_n$ is operator-norm Cauchy, then each $T_nx$ is Cauchy by $\|(T_n-T_m)x\|\le\|T_n-T_m\|\|x\|$. Set $Tx=\lim_nT_nx$. Passing finite linear combinations through the limit gives linearity. The Cauchy sequence of norms is bounded by some $C$, so $\|Tx\|\le C\|x\|$. If $\|T_n-T_m\|<\varepsilon$ for $n,m\ge N$, passage to the limit in $m$ gives $\|(T_n-T)x\|\le\varepsilon\|x\|$, proving norm convergence.

Completeness is not automatic for arbitrary $F$. Taking $E=\mathbb C$ identifies the operator space isometrically with $F$ by evaluation at one, so any incomplete $F$ gives a counterexample. In fact for nonzero $E$ necessity follows from Hahn–Banach: choose a norm-one functional $u$ attaining one at a unit vector $e$. Then $y\mapsto(x\mapsto u(x)y)$ is an isometry, and an operator limit of such maps gives the limit of their defining vectors by evaluation at $e$. For $E=0$ the operator space is always complete.
