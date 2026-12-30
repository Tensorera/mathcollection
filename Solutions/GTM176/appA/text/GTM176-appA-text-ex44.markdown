# GTM176 · Exercise A.44

- **Statement:** [ch12-s15-integral-curves-and-flows.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s15-integral-curves-and-flows.tex)
- **Status:** Solved

Suppose $\gamma([t_0,b))\subseteq K$ with $K$ compact, $b\lt \infty$. Choose $t_i\nearrow b$ in $[t_0,b)$. After passing to a subsequence $\gamma(t_i)\to p\in K$. By the fundamental theorem on flows the domain of the flow $\theta$ is open and contains $(0,p)$, so there are $\varepsilon\gt 0$ and a neighborhood $U$ of $p$ such that $\theta$ is defined on $(-\varepsilon,\varepsilon)\times U$. Choose $i$ with $\gamma(t_i)\in U$ and $t_i\gt b-\varepsilon$. The curve

```math
\widetilde\gamma(t)=\begin{cases}\gamma(t),&t\in I,\ t<b,\\\theta(t-t_i,\gamma(t_i)),&t_i-\varepsilon<t<t_i+\varepsilon,\end{cases}
```

is well defined, since both are integral curves of $X$ with the same value at $t_i$. It is an integral curve defined up to $t_i+\varepsilon\gt b$, contradicting the maximality of $\gamma$. ($b\notin I$, since the domain of a maximal integral curve is open.) $\blacksquare$
