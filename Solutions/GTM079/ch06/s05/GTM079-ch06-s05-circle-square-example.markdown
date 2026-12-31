# §6.5 — A uniquely ergodic homeomorphism which is not minimal

**Label:** §6.5 — A uniquely ergodic homeomorphism which is not minimal

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L24)

The increasing interval homeomorphism $t\mapsto t^2$ on $[0,1]$ fixes both endpoints and therefore descends to the circle obtained by identifying them. Its inverse is induced by $t\mapsto\sqrt t$. The identified endpoint $1\in K$ is fixed, so the circle system is not minimal.

Take any angular coordinate $0<t<1$. Since $t^2<t$, choose $0<a<t<b<1$ sufficiently close to $t$ that $b^2<a$. The arc represented by $(a,b)$ maps into $(0,a)$, and all further positive images remain there because squaring decreases every coordinate strictly between zero and one. The arc never returns to itself, so its points are wandering. The fixed endpoint is non-wandering, proving $\Omega(T)=\{1\}$.

By Theorem 6.15 every invariant probability is carried by this singleton. Conversely $\delta_1$ is invariant since $1$ is fixed. Hence $M(K,T)=\{\delta_1\}$, proving unique ergodicity without minimality.
