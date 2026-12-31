# Chapter 1, Primer on Set Theory, Exercise B.

**Label:** B.

[Source, line 18](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s07-ex02-exercises-for-the-primer-on-set-theory.tex#L18) · [Cardinal conventions](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s06-primer-on-set-theory.tex#L12)

**Status:** Solved

There is an injection $a\mapsto\{a\}$ from $A$ to $\mathcal P(A)$. Given any function $f:A\to\mathcal P(A)$, put $D=\{a\in A:a\notin f(a)\}$. If $D=f(b)$, then $b\in D$ iff $b\notin D$, impossible. Thus $f$ is never onto and $|A|<|\mathcal P(A)|$.

Using the well-ordering of cardinals as in the primer, the set of cardinals $y$ with $x<y\le2^x$ is nonempty by the preceding argument. Its least member is the successor cardinal $x^+$, proving existence and $x<x^+\le2^x$.

The generalized continuum hypothesis is the statement $2^\kappa=\kappa^+$ for every infinite cardinal $\kappa$, equivalently that there is no intermediate cardinal between $\kappa$ and its power-set cardinal. The infinite qualification is necessary in the usual formulation. For example $2^2=4$ while the successor cardinal of $2$ is $3$. Cantor's theorem by itself gives the inequality, not this equality.
