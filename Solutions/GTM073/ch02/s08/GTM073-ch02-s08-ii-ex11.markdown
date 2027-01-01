# 11.

**Label:** 11.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L73-L75)

(a) The subgroup $A_3\triangleleft S_3$ is cyclic of order three and $S_3/A_3$ is cyclic of order two. Both are abelian and hence nilpotent. However $S_3$ has three distinct Sylow 2-subgroups, so Proposition 7.5 excludes nilpotence. Thus the extension assertion corresponding to Theorem 7.11(ii) fails. The subgroup and quotient assertions corresponding to part (i) remain true by Exercise 7.5.

(b) Since $H\le C(G)$, it is normal. Write $q:G\to G/H$. If the quotient is nilpotent, Exercise 10 gives a normal series $G/H=Q_0\supseteq\cdots\supseteq Q_n=1$ with each successive factor central in the corresponding quotient. Put $G_i=q^{-1}(Q_i)$. These are normal in $G$ and end at $G_n=H$. For $x\in G_i$ and $g\in G$, centrality gives $q([x,g])\in Q_{i+1}$, so $[x,g]\in G_{i+1}$. Thus every lifted factor satisfies the required centrality condition. Append $H\supseteq1$, which satisfies it because $H\le C(G)$. Exercise 10 now proves that $G$ is nilpotent.
