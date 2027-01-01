# Chapter 3 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L81) · [Proposition 3.18](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L515)

**Status:** Solved

At $x$ take a decreasing neighborhood base $U_n$, obtained by taking successive finite intersections of a countable base. If $x\in\overline A$, choose $x_n\in A\cap U_n$. Every neighborhood contains some $U_N$, and hence contains $x_n$ for $n\ge N$. Conversely a limit of points of $A$ belongs to its closure because every neighborhood meets $A$.

When singletons are closed and $x$ is an accumulation point, every neighborhood meets $A$ infinitely often in the sense of containing infinitely many different points. Otherwise deleting the finitely many points other than $x$ would contradict accumulation. Thus one may choose $x_n\in A\cap U_n$ avoiding $x$ and all previous choices. Conversely a convergent sequence of distinct points eventually meets each neighborhood in points other than $x$, proving accumulation.

Continuity at $x$ sends every sequence converging to $x$ to one converging to $f(x)$ by the neighborhood definition. If continuity fails, some neighborhood $V$ of $f(x)$ has $f(U_n)\not\subseteq V$ for all $n$. Choose $x_n\in U_n$ with $f(x_n)\notin V$. This contradicts the proposed sequential condition. Only the domain needs first countability for this argument.
