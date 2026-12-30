# GTM176 · Problem 8-32

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Let $p\in S$. Every $\varphi\in G$ fixes $p$; let $V=\lbrace v\in T_pM:d\varphi_pv=v\text{ for all }\varphi\in G\rbrace$, a linear subspace. Let $B=\exp_p(B_\varepsilon(0))$ be a geodesic ball around $p$.

**$S\cap B=\exp_p(V\cap B_\varepsilon(0))$.** If $v\in V$, $|v|\lt \varepsilon$, then $\varphi(\exp_pv)=\exp_p(d\varphi_pv)=\exp_pv$, so $\exp_pv\in S$. If $x=\exp_pv\in S$ with $|v|\lt \varepsilon$, then for $\varphi\in G$, $\exp_p(d\varphi_pv)=\varphi(x)=x=\exp_pv$ and $|d\varphi_pv|=|v|\lt \varepsilon$. $\exp_p$ is injective on $B_\varepsilon(0)$, so $d\varphi_pv=v$, i.e. $v\in V$.

So in normal coordinates centered at $p$, adapted to $V$, $S\cap B$ is the slice $V\cap B_\varepsilon(0)$. So every point of $S$ has a neighborhood in $S$ which is an embedded submanifold of $M$ of dimension $\dim V$; the dimension is locally constant on $S$, hence constant on each component $S_0$. (Components of the locally Euclidean space $S$ are open in $S$.) So $S_0$ is an embedded submanifold, with $T_pS_0=V$.

**Totally geodesic.** For $p\in S_0$, $v\in T_pS_0=V$, the geodesic $\exp_p(tv)$ of $M$ is fixed by $G$ (first part), so it lies in $S$, hence in $S_0$. So every geodesic of $M$ tangent to $S_0$ at a point stays in $S_0$, and $S_0$ is totally geodesic. $\blacksquare$
