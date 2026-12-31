# Remarks after Definition 7.6 (12)

**Label:** Remarks after Definition 7.6 (12)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s02-remarks.tex#L98)

Let $Y$ be a nonempty closed invariant subset and $S=T|_Y$. For a finite open cover $\beta$ of $Y$, choose open $U_B\subset X$ with $U_B\cap Y=B$ for every $B\in\beta$. The family $\alpha=\{U_B:B\in\beta\}\cup\{X\setminus Y\}$ is an open cover of $X$.

Restrict a minimum subcover of $\bigvee_{i=0}^{n-1}T^{-i}\alpha$ to $Y$. Any intersection using $X\setminus Y$ at some time restricts to the empty set, since forward iterates of points of $Y$ remain in $Y$. Every other restriction is a member of $\bigvee_{i=0}^{n-1}S^{-i}\beta$, and these restrictions cover $Y$. Consequently the latter join has minimum cardinality no greater than the former. Taking logarithms, dividing by $n$ and passing to limits gives $h(S,\beta)\le h(T,\alpha)\le h(T)$. The supremum over finite covers of $Y$ proves $h(S)\le h(T)$.
