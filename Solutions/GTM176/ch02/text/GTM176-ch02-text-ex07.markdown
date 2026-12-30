# GTM176 · Exercise 2.7

- **Statement:** [ch02-s03-isometries.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s03-isometries.tex)
- **Status:** Solved

Recall that $\varphi$ is a local isometry if each $p\in M$ has a neighborhood $U$ such that $\varphi|_ U$ is an isometry onto an open subset of $\widetilde M$.

If $\varphi$ is a local isometry, then $(\varphi|_ U)^\ast \widetilde g=g|_ U$ for these $U$, so $\varphi^\ast \widetilde g=g$ at every point.

Conversely let $\varphi^\ast \widetilde g=g$. If $d\varphi_p(v)=0$, then $g_p(v,v)=\widetilde g(d\varphi_pv,d\varphi_pv)=0$, so $v=0$. So $d\varphi_p$ is injective, and since the dimensions are equal, it is an isomorphism. By the inverse function theorem there is a neighborhood $U$ of $p$ mapped diffeomorphically onto an open set, and on it $(\varphi|_ U)^\ast \widetilde g=g$. So $\varphi|_ U$ is an isometry onto its image. $\blacksquare$
