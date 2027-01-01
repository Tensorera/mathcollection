# 16.

[Problem List, Section 8](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s08-problem-list-section-8.tex#L5) · [Definition 8.2](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch08-relative-constructibility-and-ramified-languages.tex#L76) · [Theorem 8.17 and Definition 8.18](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch08-relative-constructibility-and-ramified-languages.tex#L408)

**Status:** Solved

Definition 8.18 defines $D_\alpha$ for formulas, while term denotation is $D(t)$. Reading the problem's expression as the denotations of terms available at stage $\alpha$, the proof of Theorem 8.17 gives $\{D(t):t\in T_\alpha\}=B_\alpha$. Indeed constants supply the injected $K$-segment, abstraction terms supply exactly the definable subsets of the preceding stage, and limits take unions.

A term denotation has ordinary rank at most its term rank. For constants this is equality. For an abstraction of rank $\beta$ its members have denotations of terms of rank below $\beta$, so the supremum of their ranks plus one is at most $\beta$. Since $T_\alpha$ uses strict inequality, $B_\alpha\subseteq L[K;F]\cap R(\alpha)$, which is contained in the class of members of rank at most $\alpha$.

The latter inclusion of the stage into the requested rank segment is strict. The ordinal $\alpha$ belongs to $L[K;F]$ and has rank $\alpha$, so it cannot occur in $B_\alpha$. Even changing the rank bound to strict inequality need not give equality. For $K=F=\varnothing$ and $\alpha=\omega+1$, $B_\alpha=L_{\omega+1}$ is countable, since it consists of sets definable over the countable hereditarily finite sets with finite parameters. Internally in $L$, its countability and Cantor's theorem give a constructible subset of $\omega$ outside that stage. Such a subset has rank at most $\omega$. Construction stage and ordinary rank therefore measure different things.
