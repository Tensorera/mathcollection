# Chapter 1 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L165)

**Status:** Solved

Given an injection $i:X\to Y$, choose $x_*\in X$. Define $p(i(x))=x$ and $p(y)=x_*$ off $i(X)$. Injectivity makes this well defined and $pi=1_X$ makes $p$ onto.

Conversely let $p:Y\to X$ be onto. Order partial sections $s:A\to Y$, $A\subseteq X$, with $p(s(x))=x$ by extension. The empty section exists. A chain has its union as an upper bound because comparable sections agree wherever both are defined. By Zorn's lemma a maximal section exists. If it misses $x$, choose $y$ with $p(y)=x$ and adjoin $(x,y)$, contradicting maximality. The resulting total section is injective since applying $p$ recovers its argument.
