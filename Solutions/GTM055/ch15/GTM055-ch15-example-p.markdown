# Chapter 15 · Example P.

**Label:** Example P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L686-L698)

**Status:** Solved

A test function on $V$ has compact support $K\subset V$. Its zero extension is smooth on $U$, since every point outside $K$ has a neighborhood on which the extension vanishes. On each fixed stage $\mathcal D_K(V)$ this extension preserves all derivative suprema over $K$. The distribution bounds on $U$ therefore restrict to the required bounds on $V$. For a regular distribution, integration of the zero extension gives $T_f|V=T_{f|V}$.

Let $U_0$ be the union of all open subsets where $T$ vanishes. For $\varphi$ supported on compact $K\subset U_0$, take a finite cover by such sets $V_i$. Choose finitely many nonnegative smooth bumps supported in these sets whose sum $b$ is positive on $K$, using small balls around each point and compactness. Group the bumps by their containing $V_i$, with group sums $b_i$. Choose a smooth cutoff $\chi$ equal to one near $K$ and supported inside $\{b>0\}$, for example by composing $b$ with a smooth scalar function equal to zero near zero and one above a positive lower bound of $b$ on $K$. The functions $\chi b_i/b$, extended by zero, are test functions supported in $V_i$ with sum one on $K$. Multiplying by $\varphi$ decomposes it into a finite sum of tests annihilated by $T$. Thus $T|U_0=0$.

The relatively closed set $S=U\setminus U_0$ has the required vanishing property. If another relatively closed set $F$ has it, then $U\setminus F\subset U_0$, hence $S\subset F$. This proves minimality and uniqueness of the support.
