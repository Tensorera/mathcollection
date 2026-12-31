# Chapter 19 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L21-L31)

**Status:** Solved

Given $\varepsilon>0$, take finite $F\subset\Gamma$ outside which every finite sum has norm below $\varepsilon$. For any subset $A$, the exceptional set $F\cap A$ gives the same tail criterion in $A$. Completeness gives a sum $s(A)$. If $A$ misses $F$, passage to the limit gives $\|s(A)\|\le\varepsilon$. For disjoint $A,B$, the pairs of finite subsets of $A,B$ correspond by union to all finite subsets of $A\cup B$, respecting inclusion. Taking limits gives $s(A\cup B)=s(A)+s(B)$, including the requested complement formula.

For a partition let $J_0$ consist of the finitely many blocks meeting $F$. For every finite $J\supset J_0$, finite additivity gives $s(\Gamma)-\sum_{\delta\in J}s(\Gamma_\delta)=s(\Gamma\setminus\bigcup_{\delta\in J}\Gamma_\delta)$. The remaining set misses $F$, so the error is at most $\varepsilon$. This proves the grouped sum formula.
