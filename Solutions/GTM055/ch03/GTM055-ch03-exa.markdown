# Chapter 3 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L5-L7)

**Status:** Solved

**(i)** Let $\mathcal C$ be a base of minimum infinite cardinality $c$. For every ordered pair $C,D\in\mathcal C$ for which there exists a $B\in\mathcal B$ with $C\subseteq B\subseteq D$, choose one such $B_{C,D}$. Let $\mathcal B_0$ be the collection of all choices. It has size at most $c^2=c$ by [Problem 1T(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L190).

For an open $U$ and $x\in U$, choose successively $D\in\mathcal C$, $B\in\mathcal B$ and $C\in\mathcal C$ with $x\in C\subseteq B\subseteq D\subseteq U$. The selected $B_{C,D}$ then contains $x$ and lies in $U$. Thus $\mathcal B_0$ is a base, and minimality of $c$ forces its cardinality to equal $c$.

**(ii)** Let $\mathcal W$ be a neighborhood base at $x$ of minimum cardinality $c$. For each $W\in\mathcal W$ choose $V_W\in\mathcal V$ contained in $W$. Every neighborhood of $x$ contains a $W$ and hence its chosen $V_W$. Thus $\mathcal V_0=\{V_W:W\in\mathcal W\}$ is a neighborhood base of size at most $c$, and minimality gives equality. This proof also covers finite local weight.
