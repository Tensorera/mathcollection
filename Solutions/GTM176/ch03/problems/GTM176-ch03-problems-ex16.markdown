# GTM176 · Problem 3-16

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the sphere is $\mathbb S^{n-1}$ with $n\ge2$ (for $n=1$ it is two points)

Consider the boost $A_t\in O^+(n,1)$ in the $(\xi^1,\tau)$-plane:

```math
\xi^1\mapsto\xi^1\cosh t+\tau\sinh t,\qquad\tau\mapsto\xi^1\sinh t+\tau\cosh t,\qquad\xi^i\mapsto\xi^i\ (i\ge2).
```

Let $p=(1,0,\dots,0,1)\in S$. $A_tp=e^tp$, so $A_t\cdot p=p$. A vector $v\in T_pS$ has $\xi^1$- and $\tau$-components $0$, so $A_tv=v$. With the notation of Problem 3-15, $h(p)=e^{-t}$ and $dF_p(v)=dh(v)Ap+hAv=e^{-t}v+dh(v)e^tp$; since $dF_p(v)\in T_pS$ has zero $\tau$-component, $dh(v)=0$ and $dF_p(v)=e^{-t}v$.

If $\widehat g$ were an invariant Riemannian metric, then $|v|_ {\widehat g}=|dF_p(v)|_ {\widehat g}=e^{-t}|v|_ {\widehat g}$ for all $t$, which is impossible for $v\neq0$. $\blacksquare$
