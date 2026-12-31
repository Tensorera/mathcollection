# GTM027 · Chapter 6 · N

- **Statement:** [ch06-ex01-problems.tex, N](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch06-ex01-problems.tex)
- **Status:** Solved

Read invariance as the equivalence for each individual bijection. Finite intersections of invariant pseudometric ball relations are invariant, hence give the required base when generating.

Conversely inside any prescribed entourage choose an invariant symmetric entourage $E_1$ by base refinement and intersection with its inverse. Continue with invariant symmetric $E_{n+1}$ whose cube lies in $E_n$ by refining iterated square roots. Start with $E_0=X^2$. The weighted path argument of 6.I gives a symmetric pseudometric with

```math
\{p<2^{-n}\}\subseteq E_n\subseteq\{p\le2^{-n}\}.
```

That proof uses separation only for definiteness, which is unnecessary here. Bijections and their inverses preserve every step cost, hence preserve the infimum. The right inclusion and $|p(x,y)-p(u,v)|\le p(x,u)+p(y,v)$ give uniform continuity. The left inclusion at level one refines the prescribed entourage, proving generation.
