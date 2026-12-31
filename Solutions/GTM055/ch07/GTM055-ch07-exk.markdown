# Chapter 7 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L67)

**Status:** Solved

Write $E=\bigcup_{n\ge1}E_n$ with $\mu(E_n)<\infty$. The partial unions $F_N=\bigcup_{n\le N}E_n$ have finite measure by finite subadditivity and are measurable subsets of $E$. Thus $\mu(F_N)\le a$. Since $F_N\uparrow E$, continuity from below gives $\mu(E)=\lim_N\mu(F_N)\le a$.

For a counterexample take $X=\{x\}$ with all subsets measurable, $\mu(\varnothing)=0$ and $\mu(X)=+\infty$. This is a measure since any disjoint sequence with nonempty union contains exactly one nonempty term. For $E=X$ every finite-measure subset is empty, so the given bound holds with $a=0$, yet $\mu(E)=+\infty$. The set $E$ is not sigma-finite.
