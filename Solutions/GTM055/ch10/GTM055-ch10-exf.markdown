# Chapter 10 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L30-L40)

**Status:** Solved

(i) For regular finite $E$, choose a compact subset and an open superset with respective errors below $\varepsilon/2$. Their total difference has measure below $\varepsilon$. Conversely such a sandwich gives $\mu(E)\le\mu(K)+\varepsilon<\infty$, since compact sets have finite measure. Both approximation errors are bounded by the sandwich discrepancy, proving regularity.

(ii) Choose sandwiches $K_E\subset E\subset U_E$ and $K_F\subset F\subset U_F$ each of discrepancy below $\varepsilon/2$. Then $K_E\setminus U_F$ is compact and $U_E\setminus K_F$ is open. They bracket $E\setminus F$, and their difference lies in $(U_E\setminus K_E)\cup(U_F\setminus K_F)$. Apply (i).

(iii) Put $E=\bigcup_n E_n$. If some member has infinite measure, its compact subsets already give inner regularity of the infinite union. Otherwise for each finite initial union choose compact subsets of its members whose total error is arbitrarily small. Their finite union approximates that initial union from inside. Continuity from below then gives inner regularity of $E$, including infinite total mass. When $\mu(E)<\infty$, choose open $U_n\supset E_n$ with $\mu(U_n\setminus E_n)<2^{-n}\varepsilon$. Their union contains $E$ with excess below $\varepsilon$. Infinite mass makes outer regularity automatic.

(iv) The empty set is regular and finite. Part (ii) gives closure under differences, and (iii) gives closure under finite unions with finiteness by subadditivity. This is a ring. If $\mu(X)<\infty$, countable unions are finite as well, giving a sigma-ring. Compact $X$ has finite measure by definition of a Borel measure.
