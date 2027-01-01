# Chapter 15 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L162-L184)

**Status:** Solved

Bounded linear functionals agreeing on the dense sequence $(x_n)$ agree everywhere, so $\sigma_n(f)=|f(x_n)|$ separates the dual. The topology these pseudonorms induce is coarser than weak-star. For fixed $x\in E$ choose $x_{n_j}\to x$ in norm. On the dual ball of radius $r$, $\sup_{\|f\|\leq r}|f(x_{n_j})-f(x)|\leq r\|x_{n_j}-x\|\to0$. Each evaluation at $x$ is thus a uniform limit of the defining evaluations and continuous for the relative pseudonorm topology. This proves equality on the ball.

With $h(t)=t/(1+t)$, the displayed metric is $\rho(f,g)=\sum_{n\geq1}2^{-n}h(|(f-g)(x_n)|)$. Separation gives definiteness, and monotonicity and subadditivity of $h$ give the triangle inequality. Each summand is controlled by the sum and the tail beyond $N$ is bounded by $2^{-N}$. These estimates identify the metric topology with that of the sequence of pseudonorms. The same proof with $|f_n(x-y)|$ gives the second displayed metric for Problem M.

Alaoglu's theorem and dilation make every closed dual ball weak-star compact. A compact metric space has a countable dense subset by taking finite $1/k$-nets and then a countable base of rational-radius balls about that subset. Every bounded subset is contained in one such ball and inherits metrizability and second countability.
