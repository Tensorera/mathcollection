# Section 9.5, Direct product verification

**Label:** Section 9.5, Direct product verification

**Source:** [Decomposition of Abelian Group Schemes, lines 10–12](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch09-s05-decomposition-of-abelian-group-schemes.tex#L10)

**Status:** Solved

For the finite subcoalgebras used in the proof, multiplication $m:C\otimes C\to E$ is a coalgebra map. Indeed $\Delta(bc)=\sum b_{(1)}c_{(1)}\otimes b_{(2)}c_{(2)}$ and $\varepsilon(bc)=\varepsilon(b)\varepsilon(c)$ are precisely its two required identities. Dualizing gives an algebra map $\delta:E^D\to C^D\otimes C^D$ as asserted at line 10.

Let $i:A_s\to A$ and $p:A\to A_s$ be the inclusion and Hopf projection, so $pi=1$. On represented groups write $q:G\to G_s$ and $s:G_s\to G$ for the corresponding arrows. Then $qs=1$. Set $G_u=\ker q$. For every $k$-algebra $R$ define

```math
\begin{aligned}
G_s(R)\times G_u(R)&\longrightarrow G(R),&(h,u)&\longmapsto s(h)u,\\
G(R)&\longrightarrow G_s(R)\times G_u(R),&g&\longmapsto(q(g),s(q(g))^{-1}g).
\end{aligned}
```

The second component of the latter map lies in the kernel because $qs=1$. The maps are mutual inverses by direct substitution. They preserve multiplication because $G$ is abelian, and they commute with scalar extension since all their operations do. This gives the asserted direct product of group schemes.
