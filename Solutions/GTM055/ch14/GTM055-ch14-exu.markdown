# Chapter 14 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L247-L261)

**Status:** Solved

If $r\geq1$, put $t=a/(a+b)$. Since $t^r\leq t$ and $(1-t)^r\leq1-t$, multiplication by $(a+b)^r$ proves $a^r+b^r\leq(a+b)^r$. For $0<p<1$ apply this with $r=1/p$ to $a^p,b^p$ and raise to the power $p$ to obtain $(a+b)^p\leq a^p+b^p$.

Thus $q(x)=\sum_n|\xi_n|^p$ is subadditive, definite and satisfies $q(\lambda x)=|\lambda|^p q(x)$. The latter identity gives scalar continuity, so this is the quasinorm in Example N, which the problem calls Example M. Truncation after index $m$ leaves quasinorm $\sum_{n>m}|\xi_n|^p\to0$, proving density of finite sequences.

If $f$ is continuous, choose $\delta>0$ so $q(x)<\delta$ implies $|f(x)|<1$. For a fixed positive $t$ with $t^p<\delta$, this applied to $te_n$ gives $|\alpha_n|=|f(e_n)|<1/t$ for all $n$. Continuity on truncations gives $f(x)=\sum_n\alpha_n\xi_n$.

Conversely repeated subadditivity of the scalar power gives $(\sum_{n=0}^m|\xi_n|)^p\leq q(x)$. Hence $\|x\|_1\leq q(x)^{1/p}$, which is at most $q(x)$ when $q(x)\leq1$. For bounded $a$, absolute convergence and $|f_a(x)|\leq\|a\|_\infty q(x)^{1/p}$ follow. This proves linearity and continuity of every functional of the indicated form.
