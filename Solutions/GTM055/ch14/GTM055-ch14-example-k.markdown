# Chapter 14 · Example K.

**Label:** Example K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L667)

**Status:** Solved

A compact exhaustion with interiors covering $U$, together with the countably many derivative orders, gives a separating sequence of pseudonorms for $D$-convergence. Thus the topology is metrizable and locally convex. Suppose $(f_p)$ is Cauchy in all these pseudonorms. For each multi-index $\alpha$, the derivatives $D^\alpha f_p$ converge uniformly on compact sets to a continuous function $g_\alpha$, by completeness for compact convergence. Put $f=g_0$.

Fix $x\in U$ and a coordinate direction $e_j$, and restrict $t$ to a small closed interval about zero whose corresponding segment lies in $U$. The fundamental theorem of calculus gives

$$D^\alpha f_p(x+te_j)-D^\alpha f_p(x)=\int_0^t D^{\alpha+e_j}f_p(x+se_j)\,ds.$$

Uniform convergence on the segment permits passage to the limit. Differentiating the resulting identity at zero gives $\partial_jg_\alpha(x)=g_{\alpha+e_j}(x)$. All these functions are continuous, so induction on the order gives $f\in C^\infty(U)$ and $D^\alpha f=g_\alpha$ for every $\alpha$. Thus $f_p\to f$ in every defining pseudonorm, proving completeness by Proposition 14.9.
