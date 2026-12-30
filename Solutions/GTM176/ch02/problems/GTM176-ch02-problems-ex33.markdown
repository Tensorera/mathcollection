# GTM176 · Problem 2-33

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $q=(\beta^1)^2+\dots+(\beta^r)^2-(\beta^{r+1})^2-\dots-(\beta^{r+s})^2$, and let $(b_i)$ be the basis of $V$ dual to $(\beta^i)$. On $P=\mathop{\mathrm{span}}(b_1,\dots,b_r)$, $q(v,v)=\sum_{i\le r}(\beta^i(v))^2$ is positive definite, and $\dim P=r$.

Let $S$ be any subspace on which $q$ is positive definite, and let $Q=\mathop{\mathrm{span}}(b_{r+1},\dots,b_n)$, on which $q$ is negative definite. If $v\in S\cap Q$, then $q(v,v)\ge0$ and $q(v,v)\le0$, so $q(v,v)=0$ and $v=0$. So $\dim S+\dim Q\le n$, i.e. $\dim S\le n-s=r$.

So $r$ is the maximum dimension of a subspace on which $q$ is positive definite. This number does not depend on the basis, and neither does $s=n-r$. $\blacksquare$
