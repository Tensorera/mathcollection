# Chapter 14 · Proposition 14.8.

**Label:** Proposition 14.8.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L620-L638)

**Status:** Solved

A countable cofinal subfamily gives the same topology because each original pseudonorm is controlled by a member of that subfamily. It also separates points. Conversely a countable family is its own countable cofinal subfamily.

For a separating sequence $(p_n)$ the sum $q(x)=\sum_{n\geq1}2^{-n}p_n(x)/(1+p_n(x))$ is a quasinorm. Indeed $t/(1+t)$ is increasing and subadditive on nonnegative reals, and separation gives definiteness. Each term is bounded by $q$, while the tail beyond $N$ is at most $2^{-N}$. These estimates identify its topology with that of the sequence. The latter is locally convex, and $q(x-y)$ metrizes it.

Conversely a metrizable locally convex topology admits a countable zero-neighborhood base $U_n$. By Proposition 14.7 choose absolutely convex neighborhoods $V_n\subset U_n$. These also form a base, since each neighborhood contains some $U_n$. The gauges $p_{V_n}$ are continuous and their open unit balls lie in $V_n$, so they induce the original topology. For $x\ne0$ metrizability supplies $U_n$ missing $x$. Hence $x\notin V_n$ and $p_{V_n}(x)\geq1$, proving separation and completing the equivalences.
