# Theorem 8.8.

**Label:** Theorem 8.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L107-L131)

For every finite $B\subseteq A$, infinitude makes $A\setminus B$ nonempty. Choice supplies $x_B\in A\setminus B$ simultaneously. Starting with $\varphi(0)=\{a\}$, recursion gives $\varphi(n+1)=\varphi(n)\cup\{x_{\varphi(n)}\}$. Define $g(0)=a$ and $g(n+1)=x_{\varphi(n)}$.

**(i)** The initial choice is in $\varphi(0)$ and each subsequent choice belongs to the set obtained by adjoining it.

**(ii)** For $n\ge1$, the choice defining $g(n)$ lies outside $\varphi(n-1)$.

**(iii)** If $m<n$, then $\varphi(m)\subseteq\varphi(n-1)$ by repeated inclusion, so (ii) gives $g(n)\notin\varphi(m)$.

For $m<n$, (i) and (iii) imply $g(m)\ne g(n)$. Any unequal natural numbers are comparable, so $g$ is injective. Its image is a denumerable subset of $A$, giving the cardinal inequality.
