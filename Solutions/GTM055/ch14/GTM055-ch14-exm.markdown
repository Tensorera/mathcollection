# Chapter 14 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L171-L182)

**Status:** Solved

Write $S_sf(t)=f(t+s)$, and let $\mathcal P$ be all finite equal-weight averages of these translations for $s\geq0$. Define $p(f)=\inf_{A\in\mathcal P}\sup_{t\geq0}(Af)(t)$. These averages commute, are closed under products, and preserve constants and order. Hence $p$ is finite, positively homogeneous and subadditive, since $\sup AB(f+g)\leq\sup Af+\sup Bg$ for independently chosen $A,B$. On constants $p(ce)=c$. Proposition 14.6 extends $ce\mapsto c$ to a real-linear $\varphi\leq p$ on all bounded functions.

For $f\geq0$, $p(-f)\leq0$ implies $\varphi(f)\geq0$. For fixed $s\geq0$ the average of $S_{js}(f-S_sf)$ for $0\leq j<N$ is $(f-S_{Ns}f)/N$. Its sup norm is at most $2\|f\|_\infty/N$. Apply domination to both signs and let $N\to\infty$ to obtain translation invariance. Positivity and normalization then give $\inf_{t\geq s}f(t)\leq\varphi(S_sf)=\varphi(f)\leq\sup_{t\geq s}f(t)$. Letting $s\to\infty$ gives (iv) and consequently (i).

For any functional already satisfying (i)–(iii), normalization follows from (i) on constants, so the same order and translation argument proves (iv). Finally $-\|f\|_\infty e\leq f\leq\|f\|_\infty e$ gives $|\varphi(f)|\leq\|f\|_\infty$, and $\varphi(e)=1$ gives (v).
