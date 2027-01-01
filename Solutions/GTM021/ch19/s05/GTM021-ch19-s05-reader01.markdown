# 19.5 — Center and derived group of a reductive group

**Label:** 19.5 (unnumbered reader exercise)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch19-s05-solvable-and-unipotent-radicals.tex#L14) · [Lemma 19.5](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch19-s05-solvable-and-unipotent-radicals.tex#L8) · [Theorem 27.5(d)](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch27-s05-simple-components.tex#L14)

**Status:** Solved

Let $G$ be connected reductive and put $R=R(G)$. The reductivity hypothesis gives $R_u(G)=e$. Since $R$ is connected solvable, its unipotent subgroup is then trivial, so the structure theorem for connected solvable groups makes $R$ a torus. A connected group normalizing a torus centralizes it by rigidity. Consequently $R=Z(G)^\circ$, the opposite inclusion following because the connected center is connected, normal and solvable.

The quotient $S=G/R$ is either trivial or semisimple. For the nontrivial case use the perfectness of connected semisimple groups proved later in Theorem 27.5(d). This is the substantive structural input beyond §19. The quotient map sends $(G,G)$ onto $(S,S)=S$, so $G=R(G,G)=Z(G)(G,G)$.

To check finiteness, realize $G$ faithfully on $V$ and decompose $V$ into the finitely many weight spaces $V_\lambda$ for the central torus $R$. Each space is $G$-stable. The derived group has determinant one on each block, whereas $R$ acts by scalars there. For $r\in R\cap(G,G)$ each scalar therefore satisfies $\lambda(r)^{\dim V_\lambda}=1$. There are only finitely many choices, and faithfulness distinguishes the elements. Finally $Z(G)/R$ is finite, so $Z(G)\cap(G,G)$ is finite as well.
