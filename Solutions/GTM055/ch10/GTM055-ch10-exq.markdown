# Chapter 10 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L109)

**Status:** Solved

First suppose $\mu(E)<\infty$. For a simple function on $E$, partition $E$ into its finitely many level sets. Choose a compact subset of each with total discarded measure below the prescribed error. Their union is compact, and each chosen level piece is clopen in that union, so the restriction is continuous. For bounded measurable $f$, choose simple functions converging uniformly to $f$. For each approximant choose a compact good set with error below $2^{-j}\varepsilon$ for $j\ge1$. Their intersection is compact, has discarded measure below $\varepsilon$, and on it $f$ is a uniform limit of continuous functions. For arbitrary finite-valued $f$, first discard $\{|f|>M\}$ of measure below $\varepsilon/2$ by continuity from above, then apply the bounded result with the remaining error budget.

For sigma-finite $E$, M gives compact sets $C_j\subset E$ covering $E$ modulo a null set. Choose increasing relatively compact open sets $U_n$ with $C_1\cup\cdots\cup C_n\subset U_n$ by A and finite unions. Put $U_0=\varnothing$ and $E_n=E\cap(U_n\setminus U_{n-1})$. These disjoint sets have finite measure. Choose compact $K_n\subset E_n$ with $f|K_n$ continuous and loss below $2^{-n}\varepsilon$. Then $G=\bigcup_nK_n$ is Borel and has the required error. To check continuity on the union, every point of $G$ lies in some $U_m$, and $G\cap U_m$ meets only $K_1,\ldots,K_m$. The closed-set pasting lemma gives continuity on their finite union, hence on $G\cap U_m$. These relatively open sets cover $G$, proving continuity there.
