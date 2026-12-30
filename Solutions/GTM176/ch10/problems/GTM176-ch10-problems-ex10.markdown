# GTM176 · Problem 10-10

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $M_1,M_2$ are nonempty

Suppose $M_1\cap M_2=\varnothing$. By compactness there are $p\in M_1$, $q\in M_2$ with $d_g(p,q)=d_g(M_1,M_2)=l\gt 0$. $M$ is complete, so there is a unit-speed minimizing geodesic $\gamma:[0,l]\to M$ from $p$ to $q$. It is a shortest curve from $M_1$ to $M_2$. By Problem 6-26(b) $\gamma'(0)\perp T_pM_1$ and $\gamma'(l)\perp T_qM_2$.

Let $n=\dim M$, and let $Q$ be the parallel transport of $T_pM_1$ along $\gamma$ to $q$. $Q$ and $T_qM_2$ are both contained in $\gamma'(l)^\perp$, of dimension $n-1$, and $\dim Q+\dim T_qM_2\ge n$. So there is a unit vector in $Q\cap T_qM_2$; let $V$ be its parallel transport along $\gamma$. $V$ is a parallel unit normal field with $V(0)\in T_pM_1$, $V(l)\in T_qM_2$.

Let $\Gamma(s,t)=\exp_{\gamma(t)}(sV(t))$. $M_1$ and $M_2$ are totally geodesic, so $\Gamma(s,0)\in M_1$ and $\Gamma(s,l)\in M_2$ for small $s$. The variation field is $V$. By Problem 10-9, with $\mathrm{II}_ 1=\mathrm{II}_ 2=0$ and $D_tV=0$,

```math
\frac{d^2}{ds^2}\Big|_0L_g(\Gamma_s)=-\int_0^lRm(V,\gamma',\gamma',V)dt=-\int_0^l\sec(V,\gamma')dt<0,
```

and the first derivative is $\langle V,\gamma'\rangle|_ 0^l=0$. So $L_g(\Gamma_s)\lt l$ for small $s\neq0$, but $\Gamma_s$ joins $M_1$ and $M_2$: a contradiction. $\blacksquare$
