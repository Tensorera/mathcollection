# Chapter 15 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L482)

**Status:** Solved

Fix a compact $K\subset\Delta$ and choose $r>0$ so its closed $2r$-neighborhood $K'$ lies in $\Delta$. For each $x\in E$ the analytic function $z\mapsto\Psi(z)x$ is bounded on $K'$. Uniform boundedness on the Banach space $E$ therefore gives $B=\sup_{z\in K'}\|\Psi(z)\|<\infty$.

For $x\in E$ and $f\in F^*$ the scalar function $g(z)=f(\Psi(z)x)$ is analytic and bounded on $K'$ by $B\|f\|\|x\|$. The scalar Cauchy difference-quotient estimate of Example E gives

$$|f((Q(\Psi;z,h)-Q(\Psi;z,k))x)|\leq B\|f\|\|x\||h-k|/r^2$$

for $z\in K$ and $0<|h|,|k|<r$. Taking suprema first over the dual unit ball of $F$, then over the unit ball of $E$, gives the same estimate in operator norm. The space $\mathcal L(E,F)$ is complete because $F$ is Banach. Its difference quotients consequently have an operator-norm limit as $h\to0$. This proves analyticity at every point. Evaluating the limit at $x$ also gives $\Psi'(z)x=(\Psi_x)'(z)$.
