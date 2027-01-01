# Chapter 8 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L227-L237)

**Status:** Solved

(i) Start with $E_1=X$. If the current remainder is negative as a set, stop. Otherwise it contains a positive-measure subset. Choose the least positive integer $k_n$ permitting $F_n\subset E_n$ with $\mu(F_n)\ge1/k_n$, and put $E_{n+1}=E_n\setminus F_n$. No subset can have measure $+\infty$ since $\mu(X)<0$. Thus $\mu(E_{n+1})\le\mu(E_n)<0$, and the integers are nondecreasing. If the construction continues forever, $\sum_n\mu(F_n)=\mu(\bigcup_nF_n)<\infty$ by the same exclusion of positive infinity. Hence $k_n\to\infty$. A positive-measure subset of $B_0=X\setminus\bigcup_nF_n$ would supply one fixed admissible integer at every stage, a contradiction. So $B_0$ is negative and $\mu(B_0)=\mu(X)-\mu(\bigcup_nF_n)\le\mu(X)<0$. A finite stop gives the same conclusion.

(ii) Change sign if necessary so that $-\infty$ is excluded. Let $b$ be the infimum of the measures of negative sets and choose negative sets $B_n$ approaching $b$, allowing provisionally $b=-\infty$. Their union $B$ is negative because every subset splits disjointly into measurable pieces of the successive $B_n$ with nonpositive measures. Thus $b\le\mu(B)\le\mu(B_n)$ for each $n$, giving $\mu(B)=b$ and excluding $b=-\infty$. If $X\setminus B$ contained a set of strictly negative measure, (i) on that restriction would supply a negative set of strictly negative measure disjoint from $B$. Adjoining it contradicts minimality. Hence $X\setminus B$ is positive, giving the Hahn partition. Reverse the roles after a sign change.
