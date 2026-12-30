# GTM176 · Problem 4-12

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

$A$ is parallel on $M$ if it is parallel along every smooth curve: $D_t(A\circ\gamma)\equiv0$.

If $\nabla A\equiv0$, then for every smooth $\gamma$, $D_t(A\circ\gamma)=\nabla_{\gamma'(t)}A=0$, by property (iii) of covariant derivatives along curves.

Conversely let $A$ be parallel along every curve. Given $p\in M$ and $v\in T_pM$, let $\gamma$ be a smooth curve with $\gamma(0)=p$, $\gamma'(0)=v$ (defined on $[0,\varepsilon)$ or $(-\varepsilon,0]$ if $p\in\partial M$ and $v$ points inward or outward). Then $\nabla_vA=D_t(A\circ\gamma)(0)=0$. So $\nabla_vA=0$ for all $v$, i.e. $\nabla A\equiv0$. $\blacksquare$
