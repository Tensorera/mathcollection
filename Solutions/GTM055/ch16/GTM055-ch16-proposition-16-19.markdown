# Chapter 16 · Proposition 16.19.

**Label:** Proposition 16.19.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L675-L688)

**Status:** Solved

Let $p_M(y)=\sup_{x\in M}|\langle x,y\rangle|$ for $M\in\mathcal A$. These pseudonorms induce a locally convex linear topology. If they all vanish at $y$, then $y$ pairs to zero with $\bigcup\mathcal A$ and hence with its algebraic span $E$ by condition (iii). Nondegeneracy gives $y=0$, so the topology is separated.

Each polar $M^0=\{p_M\leq1\}$ is a neighborhood because it contains $\{p_M<1\}$. Given a basic neighborhood specified by $p_{M_i}<\varepsilon_i$ for finitely many $i$, conditions (i) and (ii) provide $N\in\mathcal A$ containing all the sets $(2/\varepsilon_i)M_i$. Then $y\in N^0$ implies $p_{M_i}(y)\leq\varepsilon_i/2$ for every $i$. This proves the neighborhood-base claim.

For $x\in\bigcup\mathcal A$, choose $M$ containing it. Then $|\langle x,y\rangle|\leq p_M(y)$ proves continuity of the evaluation associated with $x$. Every element of $E$ is a finite linear combination of these vectors by (iii), so all evaluations are continuous.
