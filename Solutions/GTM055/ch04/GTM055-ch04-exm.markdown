# Chapter 4 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L167)

**Status:** Solved

The printed distance repeats $\lambda'$ in both positions even though the quantifier mentions $\lambda',\lambda''$. The stronger intended inequality concerns $\rho(x_{\lambda'},x_{\lambda''})$. The literal repeated-index inequality is automatic.

For each $n$ choose a Cauchy threshold $\mu_n$ for $1/n$. Put $\lambda_1=\mu_1$ and take $\lambda_{n+1}$ to be a common upper bound of $\lambda_n$ and $\mu_{n+1}$. This is a nondecreasing sequence, and any two indices beyond $\lambda_n$ give points at distance less than $1/n$. In particular the sequence $x_{\lambda_n}$ is Cauchy.

If $X$ is complete, let $x$ be its limit. Given $\varepsilon>0$ choose $n$ so that $1/n<\varepsilon/2$ and $\rho(x_{\lambda_n},x)<\varepsilon/2$. For every $\lambda\ge\lambda_n$ the triangle inequality gives $\rho(x_\lambda,x)<\varepsilon$. This proves net convergence without requiring the selected sequence of indices to be cofinal. Strict increase would be impossible in some directed sets, for instance a singleton.
